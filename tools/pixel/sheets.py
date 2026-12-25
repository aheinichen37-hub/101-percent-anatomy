"""Review sheets 1.0.0: many cards on one picture, so a whole batch is checked in a few looks.
Each cell is the question (marker composited) beside the answer.
    python3 tools/pixel/sheets.py 5 7 --out /tmp/sheets [--per 20] [--ids a,b]
"""
import argparse, json, os
from PIL import Image, ImageDraw, ImageFont
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
C, COLS = 235, 4                                     # one picture's box, cards per row


def cell(cid, names=None):
    p = os.path.join(REPO, "figs/id", cid)
    q = Image.open(p + "-q.jpg").convert("RGBA")
    m = Image.open(p + "-m.png").convert("RGBA").resize(q.size)
    q = Image.alpha_composite(q, m).convert("RGB")
    a = Image.open(p + "-a.jpg").convert("RGB")
    out = Image.new("RGB", (2 * C + 10, C + 18), "white")
    for i, im in enumerate((q, a)):
        im.thumbnail((C, C), Image.LANCZOS)
        out.paste(im, (i * (C + 4), 16))
    ImageDraw.Draw(out).text((2, 1), cid, fill="black", font=ImageFont.load_default(13))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("batches", nargs="*")
    ap.add_argument("--ids")
    ap.add_argument("--per", type=int, default=20)
    ap.add_argument("--out", default="/tmp/sheets")
    a = ap.parse_args()
    b = json.load(open(os.path.join(REPO, "tools/pixel/batches.json")))
    os.makedirs(a.out, exist_ok=True)
    sets = {"ids": a.ids.split(",")} if a.ids else {n: b[n]["cards"] for n in a.batches}
    for n, ids in sets.items():
        for k in range(0, len(ids), a.per):
            cs = [cell(c) for c in ids[k:k + a.per]]
            w, h = cs[0].size
            sh = Image.new("RGB", (w * COLS, h * -(-len(cs) // COLS)), "white")
            for i, c in enumerate(cs):
                sh.paste(c, (i % COLS * w, i // COLS * h))
            p = os.path.join(a.out, f"sheet-{n}-{k // a.per + 1}.png")
            sh.save(p)
            print(p, sh.size)


if __name__ == "__main__":
    main()
