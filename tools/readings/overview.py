"""overview 1.1.0: build one labeled overview picture for a reading from several card pictures.

Cards that share the same 3D render (same view and framing) each paint one area. This tool rebuilds the
clean render (per pixel, the median of the cards that did not paint there), paints every area in its own
colour and labels it in the side margins with a leader line.

    python3 overview.py <repo>/figs/id out.jpg ch1-abd-4:"Right hypochondriac" ch1-abd-5:Epigastric ...
Optional: --crop x0,y0,x1,y1 (in the 720 px render) to trim empty space before labels are added.
"""
import argparse, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

PAL = [(0,174,239),(255,140,66),(120,200,80),(230,80,140),(150,110,230),(250,200,40),(40,200,190),
       (235,90,70),(90,150,255),(190,140,80),(255,110,200),(110,220,140),(200,200,90),(160,90,200)]

def font(sz):
    for f in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]:
        try: return ImageFont.truetype(f, sz)
        except OSError: pass
    return ImageFont.load_default()

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("figs"); ap.add_argument("out"); ap.add_argument("cards", nargs="+")
    ap.add_argument("--crop"); ap.add_argument("--margin", type=int, default=230); ap.add_argument("--font", type=int, default=24)
    a = ap.parse_args()
    items = [(c.split(":", 1)[0], c.split(":", 1)[1]) for c in a.cards]
    Q = np.stack([np.asarray(Image.open(f"{a.figs}/{k}-q.jpg").convert("RGB"), dtype=np.float32) for k, _ in items])
    M = np.stack([np.asarray(Image.open(f"{a.figs}/{k}-m.png"))[..., 3] > 40 for k, _ in items])
    free = ~M  # cards that did not paint this pixel
    Qm = np.where(free[..., None], Q, np.nan)
    base = np.nanmedian(Qm, axis=0)
    fallback = np.median(Q, axis=0)
    base = np.where(np.isnan(base), fallback, base)
    img = base.copy()
    for i, (k, _) in enumerate(items):
        col = np.array(PAL[i % len(PAL)], np.float32)
        m = M[i]
        img[m] = img[m] * 0.45 + col * 0.55
    img = Image.fromarray(img.clip(0, 255).astype(np.uint8))
    d0 = ImageDraw.Draw(img)
    for i, (k, _) in enumerate(items):  # outline each area
        m = Image.fromarray((M[i] * 255).astype(np.uint8))
        edge = np.asarray(m.filter(__import__("PIL.ImageFilter", fromlist=["x"]).FIND_EDGES)) > 0
        arr = np.asarray(img).copy(); arr[edge] = PAL[i % len(PAL)]; img = Image.fromarray(arr)
    x0, y0, x1, y1 = (0, 0, 720, 720)
    if a.crop: x0, y0, x1, y1 = map(int, a.crop.split(","))
    img = img.crop((x0, y0, x1, y1))
    W, H = img.size; mg = a.margin
    can = Image.new("RGB", (W + 2 * mg, H + 400), "white"); can.paste(img, (mg, 0))
    d = ImageDraw.Draw(can); f = font(a.font)
    pts = []
    for i, (k, lab) in enumerate(items):
        ys, xs = np.nonzero(M[i][y0:y1, x0:x1])
        if not len(xs): print("no paint for", k, file=sys.stderr); continue
        cx, cy = int(np.median(xs)) + mg, int(np.median(ys))
        rel = (cx - mg) / W
        pts.append([cx, cy, lab, i, "L" if rel < 0.42 else "R" if rel > 0.58 else "C"])
    for p in sorted([p for p in pts if p[4] == "C"], key=lambda p: p[1]):
        nl = sum(q[4] == "L" for q in pts); nr = sum(q[4] == "R" for q in pts)
        p[4] = "L" if nl <= nr else "R"
    def wrap(t):
        words, lines = t.split(), [""]
        for w in words:
            tryl = (lines[-1] + " " + w).strip()
            if d.textlength(tryl, font=f) <= mg - 26 or not lines[-1]: lines[-1] = tryl
            else: lines.append(w)
        return lines
    lh = a.font + 6
    for side in "LR":
        s = sorted([p for p in pts if p[4] == side], key=lambda p: p[1])
        y = 10
        for p in s:
            lines = wrap(p[2]); bh = lh * len(lines)
            ty = max(p[1] - bh // 2, y); y = ty + bh + 12
            tw = max(d.textlength(l, font=f) for l in lines)
            tx = 12 if side == "L" else W + 2 * mg - 12 - tw
            ax = tx + tw + 6 if side == "L" else tx - 6
            col = PAL[p[3] % len(PAL)]
            d.line([(ax, ty + bh // 2), (p[0], p[1])], fill=(40, 40, 40), width=2)
            d.ellipse([p[0] - 5, p[1] - 5, p[0] + 5, p[1] + 5], fill=col, outline=(30, 30, 30))
            d.rounded_rectangle([tx - 6, ty - 3, tx + tw + 6, ty + bh + 3], 7, fill="white", outline=col, width=3)
            for j, l in enumerate(lines): d.text((tx, ty + j * lh), l, fill=(20, 20, 20), font=f)
            d._bottoms = getattr(d, "_bottoms", []) + [ty + bh + 3]
    bottom = max([H] + [b for b in getattr(d, "_bottoms", [])])
    can = can.crop((0, 0, W + 2 * mg, bottom + 8))
    can.save(a.out, quality=86)
    print("wrote", a.out, can.size)

main()
