"""readings build 1.1.0: render tools/readings/readings/ch*.md into index.html.

Writes one JSON object between the /*RD*/ and /*END RD*/ markers:
  { "<deck id>": {"i": "<svg icon>", "h": "<reading html>"} }
Pictures (![caption](img/<file>)) become tap-to-enlarge figures served from figs/readings/
(tools/readings/readings/img is a link to that folder). Picture placeholders ([picture: ...])
are skipped until the art exists. Quick checks become
tap-to-reveal boxes. Unit 1 decks use the hand-drawn icons in icons.py; the rest use a book.

    python3 tools/readings/build.py index.html
Run tools/readings/check_readings.py first (it must PASS).
"""
import html, json, pathlib, re, sys

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE))
from icons import ICONS  # noqa: E402

BOOK = ('<g fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round">'
        '<path d="M6 9c5-2 10-2 14 1v23c-4-3-9-3-14-1zM34 9c-5-2-10-2-14 1v23c4-3 9-3 14-1z"/></g>')


def inline(t):
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", html.escape(t, quote=False))


def render(lines):
    out, para, lst = [], [], []
    kind = ["ul"]

    def flush():
        nonlocal para, lst
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>"); para = []
        if lst:
            out.append(f"<{kind[0]}>" + "".join(f"<li>{inline(x)}</li>" for x in lst) + f"</{kind[0]}>"); lst = []

    for l in lines:
        if not l.strip():
            flush(); continue
        if l.startswith("[picture:"):
            flush(); continue
        m = re.match(r"^!\[(.*)\]\(img/([\w.-]+)\)\s*$", l)
        if m:
            flush()
            cap, f = m.group(1), m.group(2)
            alt = html.escape(cap.split(". ")[0], quote=True)
            out.append(f'<figure class="rfig"><button type="button" class="rzoom" aria-label="Enlarge picture">'
                       f'<img src="figs/readings/{f}" alt="{alt}" loading="lazy" decoding="async"></button>'
                       f'<figcaption>{inline(cap)}</figcaption></figure>')
            continue
        if l.startswith("? "):
            flush(); q, _, a = l[2:].partition("|")
            out.append(f'<div class="rchk"><small>Quick check</small><p>{inline(q.strip())}</p>'
                       f'<button type="button" class="btn rrev">Show answer</button><p class="rans" hidden>{inline(a.strip())}</p></div>')
            continue
        m = re.match(r"^(\d+)\. (.*)", l)
        if m or l.startswith("- "):
            k = "ol" if m else "ul"
            if para or (lst and kind[0] != k):
                flush()
            kind[0] = k
            lst.append(m.group(2) if m else l[2:]); continue
        if l.endswith(":") and len(l) < 40 and not lst:
            flush(); out.append(f"<h4>{inline(l[:-1])}</h4>"); continue
        if lst:
            flush()
        para.append(l)
    flush()
    return "".join(out)


def build():
    data = {}
    for f in sorted((HERE / "readings").glob("ch*.md")):
        cur = None
        for line in f.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^##\s+([\w-]+)\s*$", line)
            if m:
                cur = data.setdefault(m.group(1), {"lines": []}); continue
            if cur is None or re.match(r"^(icon|sources|nobold):", line):
                continue
            cur["lines"].append(line)
    out = {}
    for did, v in data.items():
        icon = ICONS.get(did, BOOK)
        out[did] = {"i": f'<svg viewBox="0 0 40 40" aria-hidden="true">{" ".join(icon.split())}</svg>',
                    "h": render(v["lines"])}
    return out


def main():
    page = pathlib.Path(sys.argv[1])
    src = page.read_text(encoding="utf-8")
    blob = json.dumps(build(), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    new, n = re.subn(r"/\*RD\*/.*?/\*END RD\*/", lambda _: "/*RD*/" + blob + "/*END RD*/", src, flags=re.S)
    if n != 1:
        sys.exit("markers /*RD*/ ... /*END RD*/ not found exactly once")
    page.write_text(new, encoding="utf-8")
    print(f"readings build 1.1.0: {len(json.loads(blob.replace('<\\/', '</')))} readings written")


if __name__ == "__main__":
    main()
