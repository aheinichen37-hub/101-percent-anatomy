"""check_readings 1.2.0: automatic checks for 101% readings.

Usage: python3 check_readings.py cards.json readings/ [--unit ch1] [--review review.md]

Reading file format (one file per unit, e.g. readings/ch1.md):

    ## ch1-dir
    icon: two arrows pointing apart from a midline
    sources: OpenStax A&P 2e 1.6
    Paragraph text. Card terms in **bold**.

    ? Check question | answer (must be a card in this deck)

    - **Term**: short list lines are fine for big region decks
    nobold: 46 (why this card is covered without bold)
    ![Caption with credit](img/ch1-abd-regions.jpg)   (picture, path relative to the readings folder)
    [picture: what the picture must show, every label it needs]   (placeholder until the art exists)

Errors (must be zero to pass):
  E1 a regular deck has no reading / a reading names an unknown or special deck
  E2 a **bold** term is not a card (name or accepted answer) in that deck
  E3 a card in the deck is never bolded (and not listed under nobold:)
  E4 a check answer is not a card in the deck
  E5 fewer than 2 or more than 5 checks
  E6 word count outside the allowed range for the deck size
  E7 missing icon: or sources: line
  E8 a check's answer word appears in its own question (gives it away)
  E9 a picture file is missing, a picture has no caption, or a placeholder has no description
  W3 a reading has no picture or picture placeholder
Warnings (read them, then decide):
  W1 sentences with numbers -> must be verified against a source
  W2 very long sentence (over 35 words)
The --review file pairs every paragraph with the card clues for its bold terms,
for the human/Claude accuracy pass that no script can do.
"""
import json, re, sys, pathlib, argparse

def norm(s):
    s = re.sub(r"[^a-z0-9 ]+", " ", s.lower()).strip()
    return re.sub(r"\s+", " ", s)

def variants(s):
    n = norm(s); out = {n}
    for suf in ("es", "s"):
        if n.endswith(suf): out.add(n[: -len(suf)])
    out.add(n + "s"); out.add(n + "es")
    if n.endswith("y"): out.add(n[:-1] + "ies")
    if n.endswith("ies"): out.add(n[:-3] + "y")
    return out

def word_range(ncards):
    lo = 100  # short is fine: readings are a 1-3 minute warm-up
    hi = 330 + 9 * ncards
    return lo, hi

def parse(path):
    secs, cur = {}, None
    for raw in pathlib.Path(path).read_text(encoding="utf-8").splitlines():
        line = raw.rstrip()
        m = re.match(r"^##\s+([\w-]+)\s*$", line)
        if m:
            cur = {"id": m.group(1), "icon": "", "sources": "", "nobold": [], "checks": [], "body": [], "file": str(path)}
            secs[cur["id"]] = cur; continue
        if cur is None: continue
        if line.startswith("icon:"): cur["icon"] = line[5:].strip(); continue
        if line.startswith("sources:"): cur["sources"] = line[8:].strip(); continue
        if line.startswith("nobold:"): cur["nobold"].append(line[7:].split("(")[0].strip()); continue
        if line.startswith("? "):
            q, _, a = line[2:].partition("|"); cur["checks"].append((q.strip(), a.strip())); continue
        cur["body"].append(line)
    return secs

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cards"); ap.add_argument("folder")
    ap.add_argument("--unit"); ap.add_argument("--review")
    a = ap.parse_args()
    units = json.load(open(a.cards))
    decks = {d["id"]: (u, d) for u in units for d in u["decks"] if not d["kind"]}
    special = {d["id"] for u in units for d in u["decks"] if d["kind"]}
    secs = {}
    for f in sorted(pathlib.Path(a.folder).glob("ch*.md")): secs.update(parse(f))
    want = [i for i, (u, _) in decks.items() if not a.unit or u["id"] == a.unit]
    errs, warns, review = [], [], []
    for sid in secs:
        if sid in special: errs.append(f"E1 {sid}: is an Application/Order deck; readings are for regular decks")
        elif sid not in decks: errs.append(f"E1 {sid}: no such deck in the app")
    for did in want:
        u, d = decks[did]
        s = secs.get(did)
        if not s: errs.append(f"E1 {did}: no reading yet"); continue
        names = {}
        for c in d["items"]:
            for t in [c["name"]] + c["accept"]:
                for v in variants(t): names.setdefault(v, c)
        holds = [l for l in s["body"] if l.startswith("[picture:")]
        for l in holds:
            if len(l.strip()) < 25 or not l.rstrip().endswith("]"): errs.append(f"E9 {did}: placeholder needs a real description: {l}")
        imgs = [l for l in s["body"] if l.startswith("![")]
        if not imgs and not holds: warns.append(f"W3 {did}: no picture or placeholder")
        for l in imgs:
            m = re.match(r"!\[(.*?)\]\((.+?)\)", l)
            if not m or not m.group(1).strip(): errs.append(f"E9 {did}: picture line needs a caption: {l}")
            elif not (pathlib.Path(a.folder) / m.group(2)).exists(): errs.append(f"E9 {did}: missing picture {m.group(2)}")
        text = "\n".join(l for l in s["body"] if not l.startswith(("![", "[picture:")))
        bold = re.findall(r"\*\*(.+?)\*\*", text)
        hit = set()
        for b in bold:
            c = names.get(norm(b))
            if not c: errs.append(f"E2 {did}: bold '{b}' is not a card in {d['name']}")
            else: hit.add(c["name"])
        nob = {norm(x) for x in s["nobold"]}
        for c in d["items"]:
            if c["name"] not in hit and norm(c["name"]) not in nob:
                errs.append(f"E3 {did}: card '{c['name']}' is never bolded")
        for q, ans in s["checks"]:
            if norm(ans) not in names: errs.append(f"E4 {did}: check answer '{ans}' is not a card")
            elif re.search(r"\b" + re.escape(norm(ans)) + r"\b", norm(q)):
                errs.append(f"E8 {did}: check '{q}' contains its own answer")
        if not 2 <= len(s["checks"]) <= 5: errs.append(f"E5 {did}: {len(s['checks'])} checks (want 2-5)")
        words = len(re.findall(r"[A-Za-z0-9']+", re.sub(r"\*\*", "", text)))
        lo, hi = word_range(len(d["items"]))
        if not lo <= words <= hi: errs.append(f"E6 {did}: {words} words (allowed {lo}-{hi} for {len(d['items'])} cards)")
        if not s["icon"] or not s["sources"]: errs.append(f"E7 {did}: missing icon: or sources:")
        plain = re.sub(r"\*\*", "", text)
        for sent in re.split(r"(?<=[.!?])\s+", plain):
            if re.search(r"\d", sent) and sent.strip(): warns.append(f"W1 {did}: verify number: {sent.strip()}")
            if len(sent.split()) > 35: warns.append(f"W2 {did}: long sentence ({len(sent.split())} words)")
        review.append(f"## {did} - {d['name']} ({words} words, {len(s['checks'])} checks, {len(imgs)} pictures)\nsources: {s['sources']}\n")
        for l in imgs: review.append(f"    picture: {l}  -> open it and confirm every label matches the text")
        for l in holds: review.append(f"    TO MAKE: {l}")
        for para in [p for p in re.split(r"\n\s*\n", text) if p.strip()]:
            review.append(para.strip())
            for b in dict.fromkeys(re.findall(r"\*\*(.+?)\*\*", para)):
                c = names.get(norm(b))
                if c: review.append(f"    - card {c['name']}: {c['clue']}")
            review.append("")
        for q, ans in s["checks"]:
            c = names.get(norm(ans)); review.append(f"    ? {q} -> {ans}  [card: {c['clue'] if c else 'NOT A CARD'}]")
        review.append("")
    if a.review: pathlib.Path(a.review).write_text("\n".join(review), encoding="utf-8")
    for w in warns: print(w)
    for e in errs: print(e)
    print(f"\n{len(want)} decks checked: {len(errs)} errors, {len(warns)} warnings -> {'PASS' if not errs else 'FAIL'}")
    sys.exit(1 if errs else 0)

if __name__ == "__main__":
    main()
