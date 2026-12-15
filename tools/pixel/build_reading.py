"""Labeled pixel-art pictures for the deck readings (pixel style v1.1.0). Version 1.0.0.

A reading picture is a whole OpenStax figure (or one panel of it) redrawn as pixel art, with
its labels set again in the pixel font in the side margins:

1. Read the figure's own labels (tesseract) and find each label's leader line; the leader's
   far end is the spot the label names. So every spot comes from the textbook, not a guess.
2. Keep the labels the reading asks for (matched to the placeholder's list of terms).
3. Wipe the text and leaders, pixelate the drawing, and lay the labels out down the left and
   right margins in y order, each with a 1-px leader ending in a square dot.
4. Add the credit line along the bottom. Save a PNG at 3x.

Hand spots ("add") can be given for terms the figure doesn't label; they are marked in
the spec so they can be checked.

  python3 tools/pixel/build_reading.py --ids ch1-reg-p1 [--out figs/readings]
"""
import argparse
import difflib
import json
import os
import re
import sys

import cv2
import numpy as np
import pytesseract
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import pixelize as px  # noqa: E402

F = 3
FONT = ImageFont.truetype(os.path.join(HERE, "Silkscreen-Regular.ttf"), 8)
INK = px.OUTLINE
LINE = 7           # 5-px caps + 2 px gap
TOP = 4            # Silkscreen's ascent above the caps at 8 px
SPECS = {}
for _f in sorted(__import__("glob").glob(os.path.join(HERE, "specs", "batch-*.json"))):
    for _k, _v in json.load(open(_f)).items():
        _v["_batch"] = os.path.basename(_f)[6:-5]
        SPECS[_k] = _v


# ---------- reading the figure's own labels -------------------------------------------------

def ocr_labels(img):
    """Label blocks: [{'text', 'box' (x0,y0,x1,y1) in img px}], words joined by proximity."""
    g = img.convert("L")
    big = g.resize((g.width * 3, g.height * 3), Image.LANCZOS)
    big = Image.fromarray(((np.asarray(big) > 110) * 255).astype(np.uint8))   # text is dark ink
    d = pytesseract.image_to_data(big, config="--psm 11", output_type=pytesseract.Output.DICT)
    words = []
    for i, t in enumerate(d["text"]):
        if t.strip() and float(d["conf"][i]) > 35 and re.search(r"[A-Za-z]{2}", t):
            x, y, w, h = (d[k][i] // 3 for k in ("left", "top", "width", "height"))
            words.append([t.strip(), x, y, x + w, y + h])
    # union words that sit on one line (gap < 1.2 em) or stacked lines of one label
    n = len(words)
    parent = list(range(n))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a
    for i in range(n):
        for j in range(i + 1, n):
            a, b = words[i], words[j]
            h = max(a[4] - a[2], b[4] - b[2], 8)
            same_line = abs(a[2] - b[2]) < h * 0.6 and (b[1] - a[3] < h * 1.3 and a[1] - b[3] < h * 1.3)
            stacked = (0 < b[2] - a[4] < h * 0.8 or 0 < a[2] - b[4] < h * 0.8) and abs(a[1] - b[1]) < h * 1.5
            if same_line or stacked:
                parent[find(i)] = find(j)
    groups = {}
    for i, w in enumerate(words):
        groups.setdefault(find(i), []).append(w)
    out = []
    for g in groups.values():
        g.sort(key=lambda w: (w[2] // 6, w[1]))
        out.append({"text": " ".join(w[0] for w in g),
                    "box": (min(w[1] for w in g), min(w[2] for w in g), max(w[3] for w in g), max(w[4] for w in g))})
    return out


def match_term(text, terms):
    """The placeholder term this label names: the bracketed adjective first, else any word."""
    t = text.lower()
    cands = re.findall(r"\(([a-z ]+)\)", t) + [t] + t.replace("(", " ").replace(")", " ").split()
    best, score = None, 0.0
    for c in cands:
        c = c.strip(" .,")
        for term in terms:
            r = difflib.SequenceMatcher(None, c, term.lower()).ratio()
            if r > score:
                best, score = term, r
    return (best, score) if score >= 0.78 else (None, score)


def leader_end(box, leader_mask, rgb):
    """The far end of the leader that starts at this label box, or None."""
    x0, y0, x1, y1 = box
    H, W = leader_mask.shape
    n, cc = cv2.connectedComponents((leader_mask > 0).astype(np.uint8), connectivity=8)
    zone = np.zeros_like(leader_mask, bool)
    zone[max(0, y0 - 10):y1 + 11, max(0, x0 - 14):x1 + 15] = True
    best = None
    for c in set(np.unique(cc[zone])) - {0}:
        ys, xs = np.nonzero(cc == c)
        if len(xs) < 12:
            continue
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        dx = np.maximum(0, np.maximum(x0 - xs, xs - x1))
        dy = np.maximum(0, np.maximum(y0 - ys, ys - y1))
        dist = np.hypot(dx, dy)
        k = int(dist.argmax())
        if dist[k] < 15:
            continue
        if best is None or dist[k] > best[2]:
            best = (int(xs[k]), int(ys[k]), float(dist[k]))
    return None if best is None else best[:2]


# ---------- layout ---------------------------------------------------------------------------

def wrap(text, width):
    words, lines, cur = text.upper().split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if cur and FONT.getlength(t) > width:
            lines.append(cur)
            cur = w
        else:
            cur = t
    lines.append(cur)
    return lines[:2] if len(lines) <= 2 else [lines[0], " ".join(lines[1:])]


def column(items, top, bottom):
    """Spread labels down a margin in the order of their spots, no overlaps."""
    items.sort(key=lambda it: it["pt"][1])
    y = top
    for it in items:
        h = LINE * len(it["lines"]) + 2
        want = it["pt"][1] - h // 2
        it["y"] = max(y, want)
        y = it["y"] + h + 1
    over = y - bottom
    if over > 0:                                        # pushed past the bottom: pack upward
        y = bottom
        for it in reversed(items):
            h = LINE * len(it["lines"]) + 2
            it["y"] = min(it["y"], y - h)
            y = it["y"] - 1
    return items


def build(pid, out_dir, report):
    spec = SPECS[pid]
    fig = Image.open(os.path.join(REPO, "figs", spec["fig"] + ".jpg")).convert("RGB")
    if spec.get("crop"):
        fig = fig.crop(tuple(spec["crop"]))
    rgb = np.ascontiguousarray(np.asarray(fig))
    terms = list(spec["spots"])
    labs = ocr_labels(fig)
    keep = spec.get("keep_lines")
    lmask = np.zeros(rgb.shape[:2], np.uint8) if keep else px.leaders_and_clean(rgb)[0]
    # leaders proper: also the dark strokes the colour test kept, near label boxes
    gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    thin = ((cv2.morphologyEx(gray, cv2.MORPH_BLACKHAT, np.ones((5, 5), np.uint8)) > 22)).astype(np.uint8) * 255
    ox, oy = (spec.get("crop") or [0, 0])[:2]
    textmask = np.zeros(gray.shape, np.uint8)
    for lb in labs:
        x0, y0, x1, y1 = lb["box"]
        cv2.rectangle(textmask, (x0 - 2, y0 - 2), (x1 + 2, y1 + 2), 255, -1)
    leader_any = lmask.copy() if keep else cv2.bitwise_or(lmask, cv2.bitwise_and(thin, cv2.bitwise_not(textmask)))
    found = {t: {"term": t, "pt": (x - ox, y - oy), "ocr": "spec"} for t, (x, y) in spec["spots"].items()}
    missing = [t for t in terms if t not in found]

    # wipe text and leaders, then pixelate the drawing
    # label text: only the glyph strokes are painted out (inpainted from the pixels right next
    # to them), so lines and organs under a label survive; leaders: inpainted whole
    for x0, y0, x1, y1 in spec.get("wipe", []):                # hand boxes over text OCR missed
        cv2.rectangle(textmask, (x0 - ox, y0 - oy), (x1 - ox, y1 - oy), 255, -1)
    for x1, y1, x2, y2 in spec.get("erase_lines", []):         # hand-listed leaders to remove
        cv2.line(leader_any, (x1 - ox, y1 - oy), (x2 - ox, y2 - oy), 255, 3)
    box = cv2.dilate(textmask, np.ones((5, 5), np.uint8)) > 0
    glyph = box & (gray < 165)
    paper = box & (cv2.medianBlur(rgb, 21).min(-1) > 225)
    clean = rgb.copy()
    clean[paper] = 255
    inp = (glyph & ~paper) | (cv2.dilate(leader_any, np.ones((3, 3), np.uint8)) > 0)
    inp = cv2.dilate(inp.astype(np.uint8), np.ones((3, 3), np.uint8))
    clean = cv2.inpaint(clean, inp * 255, 3, cv2.INPAINT_TELEA)
    if not keep:
        clean = px.remove_leaders(clean)
    k = spec.get("scale", 1.0)
    big = Image.fromarray(clean).resize((round(clean.shape[1] * k * F / F), round(clean.shape[0] * k)), Image.LANCZOS)
    small, _ = px.pixelize(big, F, 1, leaders=False, merge=spec.get("merge", 10))
    art = px.to_rgb(small)
    s = (art.shape[1] / rgb.shape[1], art.shape[0] / rgb.shape[0])     # fig px -> art px

    # margins for the labels, credit strip at the bottom
    margin = spec.get("margin", 84)
    credit = spec["credit"].upper()
    ch, cw = art.shape[:2]
    Wt, Ht = cw + 2 * margin, ch + 8 + 12
    canvas = Image.new("RGB", (Wt, Ht), px.BG)
    canvas.paste(Image.fromarray(art), (margin, 4))
    d = ImageDraw.Draw(canvas)
    d.fontmode = "1"
    mid = cw / 2
    left, right = [], []
    for it in found.values():
        x, y = it["pt"]
        it["pt"] = (int(margin + x * s[0]), int(4 + y * s[1]))
        it["lines"] = wrap(it["term"], margin - 10)
        (left if x * s[0] < mid else right).append(it)
    column(left, 4, ch + 4)
    column(right, 4, ch + 4)
    for side, items in (("L", left), ("R", right)):
        for it in items:
            tw = int(max(FONT.getlength(l) for l in it["lines"]))
            h = LINE * len(it["lines"])
            if side == "L":
                tx = margin - 6 - tw
                lx = margin - 4
            else:
                tx = margin + cw + 6
                lx = margin + cw + 3
            ly = it["y"] + LINE // 2
            d.line((lx, ly, it["pt"][0], it["pt"][1]), fill=INK, width=1)
            d.rectangle((it["pt"][0] - 1, it["pt"][1] - 1, it["pt"][0], it["pt"][1]), fill=INK)
            for i, l in enumerate(it["lines"]):
                if side == "L":
                    d.text((margin - 6 - FONT.getlength(l), it["y"] + LINE * i - TOP + 1), l, font=FONT, fill=INK)
                else:
                    d.text((tx, it["y"] + LINE * i - TOP + 1), l, font=FONT, fill=INK)
    # credit line, wrapped to the width
    cl = wrap(credit, Wt - 8) if FONT.getlength(credit) > Wt - 8 else [credit]
    if len(cl) > 1:
        ext = Image.new("RGB", (Wt, Ht + LINE), px.BG)
        ext.paste(canvas, (0, 0))
        canvas, Ht = ext, Ht + LINE
        d = ImageDraw.Draw(canvas)
        d.fontmode = "1"
    for i, l in enumerate(cl):
        d.text((4, Ht - 4 - LINE * (len(cl) - i) + 2 - TOP + 1), l, font=FONT, fill=(0x6d, 0x66, 0x70))
    out = canvas.resize((Wt * F, Ht * F), Image.NEAREST)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, pid + ".png")
    out.save(path)
    report[pid] = {"file": os.path.relpath(path, REPO), "size": out.size, "labels": len(found),
                   "missing": missing, "spots": {t: list(v["pt"]) for t, v in found.items()},
                   "ocr": {t: v["ocr"] for t, v in found.items()}}
    return report[pid]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids")
    ap.add_argument("--out", default=os.path.join(REPO, "figs", "readings"))
    a = ap.parse_args()
    ids = a.ids.split(",") if a.ids else list(SPECS)
    for pid in ids:
        rp = os.path.join(HERE, "reports", f"readings-batch-{SPECS[pid]['_batch']}.json")
        report = json.load(open(rp)) if os.path.exists(rp) else {}
        r = build(pid, a.out, report)
        print(pid, r["size"], f"{r['labels']} labels", "missing:", r["missing"])
        json.dump(report, open(rp, "w"), indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
