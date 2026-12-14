"""Test build packer (v1.2.0: --cards packs only the listed cards' pictures; 1.1.0: --checks picks the checklist).

Packs index.html plus the chosen units' pictures (as data URIs) into one page that can be published
as a private claude.ai artifact for phone testing. It opens on the first chosen unit with a checklist.
The real app and saved progress are untouched (an artifact has its own storage).

  python3 tools/rework/testbuild.py --units 1,2,3 --out /tmp/test.html --title "Test build 4.2.0"
"""
import argparse, base64, glob, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")

CHECKS_PICTURES = [
    ["Pictures appear", "Open an identification deck (bones, heart, vessels, digestive). New cards near the end of a deck now show a picture."],
    ["Spot is right", "The blue spot sits on the structure the answer names. Flag any card where it points at the wrong thing."],
    ["No giveaways", "No leftover label in the picture spells out the answer."],
    ["Answer picture", "After answering, the picture names the structure."],
    ["Readable on your phone", "Spots and small structures (carpals, nerves, heart nodes) are big enough to see."],
]

CHECKS_ALLPICS = [
    ["Every picture card has one", "In picture decks, cards that showed only a clue now show a picture too."],
    ["3D body", "Body regions, abdominal quadrants and regions, planes and the dermatome are painted on a 3D body."],
    ["3D bones and joints", "Rib parts, costal facets, spinal curves, arches, IT band, calcaneal tendon and the joint cards in Unit 9."],
    ["Arm nerves", "Unit 13 nerves: the asked nerve is blue, the other four yellow."],
    ["Diagrams", "Idea cards (membranes, tissues, skin, nephron, stomach, liver, ECG, blood) show a drawing with the answer in blue."],
    ["Right thing is blue", "Flag any card where the blue part is wrong or hard to see on your phone."],
]

CHECK = [
    ["Close answers", "Type part of a name (e.g. 'cranial' for Cranial cavity). You get a hint and one free retry per card."],
    ["Mixed-up answers", "Answer with another card's name. It tells you what that one is."],
    ["Loose wording", "Change word order or drop 'the/of' ('sternum body'). It should still go green."],
    ["Different wordings", "Play a deck twice: the same card is asked a different way."],
    ["Why line", "After each answer, a green 'Why:' line explains it."],
    ["Application deck", "Mixed earns stars; Clinic only and Gym only are practice."],
    ["Put It in Order", "Tap items in order and check. Try one wrong order, and try it in multiple choice."],
    ["New cards and decks", "New cards sit at the end of decks. New decks never lock a mastery check."],
]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--units", required=True, help="e.g. 1,2,3 (with --cards: the units the cards are in)")
    ap.add_argument("--cards", help="JSON file with a list of card ids: pack only these cards' pictures")
    ap.add_argument("--jpeg-quality", type=int, help="re-encode JPEGs at this quality to fit the 32 MB artifact cap")
    ap.add_argument("--out", required=True)
    ap.add_argument("--title", default="Test build")
    ap.add_argument("--checks", default="rework", choices=["rework", "pictures", "allpics"])
    a = ap.parse_args()
    units = [u.strip() for u in a.units.split(",") if u.strip()]
    s = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    files = []
    if a.cards:
        for c in json.load(open(a.cards)):
            files += glob.glob(os.path.join(ROOT, "figs", "id", f"{c}-[qma].*"))
    else:
        for u in units:
            files += glob.glob(os.path.join(ROOT, "figs", f"{u}.*")) + glob.glob(os.path.join(ROOT, "figs", "id", f"ch{u}-*"))
    m = {}
    for f in sorted(set(files)):
        rel = os.path.relpath(f, ROOT).replace(os.sep, "/")
        mime = "image/png" if f.endswith(".png") else "image/jpeg"
        data = open(f, "rb").read()
        if a.jpeg_quality and mime == "image/jpeg":
            import io
            from PIL import Image
            buf = io.BytesIO()
            Image.open(io.BytesIO(data)).convert("RGB").save(buf, "JPEG", quality=a.jpeg_quality)
            data = buf.getvalue()
        m[rel] = f"data:{mime};base64," + base64.b64encode(data).decode()
    shim = ("<script>/* TEST BUILD: pictures packed into this page */const TBF=" + json.dumps(m) + ";"
            "const tbFix=el=>{const a=el.getAttribute&&el.getAttribute('src');if(a&&TBF[a])el.setAttribute('src',TBF[a]);};"
            "new MutationObserver(ms=>{for(const m of ms){if(m.type==='attributes')tbFix(m.target);else m.addedNodes.forEach(n=>{if(n.nodeType!==1)return;"
            "if(n.tagName==='IMG')tbFix(n);n.querySelectorAll&&n.querySelectorAll('img').forEach(tbFix);});}})"
            ".observe(document.documentElement,{subtree:true,childList:true,attributes:true,attributeFilter:['src']});</script>")
    i = s.index("<script")
    s = s[:i] + shim + s[i:]
    lst = "".join(f"<li><b>{t}</b>{d}</li>" for t, d in
                  {"pictures": CHECKS_PICTURES, "allpics": CHECKS_ALLPICS}.get(a.checks, CHECK))
    units_txt = ", ".join(units)
    first = "ch" + units[0]
    tail = ("<script>/* TEST BUILD ONLY */setTimeout(()=>{try{view={page:'unit',unit:'" + first + "'};render();scrollTo(0,0);"
            "$('#modalSlot').innerHTML=`<div class=\"scrim\"><div class=\"modal\" role=\"dialog\" aria-modal=\"true\" aria-labelledby=\"tb\">"
            f"<h3 id=\"tb\">{a.title}: Units {units_txt}</h3><p>{'Only the new pictures are packed here.' if a.cards else 'Only these units have pictures here.'} Your real progress isn't touched. "
            "Use the menu to switch units.</p>"
            f"<ul class=\"rules\">{lst}</ul><div class=\"btnrow\"><button class=\"btn primary\" id=\"tb-x\">Start testing</button></div></div></div>`;"
            "$('#tb-x').onclick=()=>{$('#modalSlot').innerHTML='';};}catch(e){console.error(e);}},500);</script>\n</body></html>")
    assert s.count("</body></html>") == 1
    s = s.replace("</body></html>", tail)
    s = re.sub(r"(<title>[^<]*</title>)", r'\1<meta name="claude:search" content="Test build of a phone study game for anatomy and physiology. Players answer typed and multiple-choice questions, put items in order and work through clinic and gym scenarios. Dark, card-based quiz app.">', s, count=1)
    open(a.out, "w", encoding="utf-8").write(s)
    print(f"{a.out}: {len(m)} pictures, {os.path.getsize(a.out)/1e6:.1f} MB")

if __name__ == "__main__":
    main()
