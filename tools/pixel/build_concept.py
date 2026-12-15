"""Idea pictures for the deck readings, in pixel style v1.1.0. Version 1.0.0.

Loops, chains and step strips drawn straight on the pixel grid (boxes, arrows, pixel-font
text). Any anatomy in them is cut from OpenStax figures and pixelated, never drawn from
scratch.

  python3 tools/pixel/build_concept.py --ids ch1-home-p1,ch1-lvl-p1 [--out figs/readings]
"""
import argparse
import json
import os
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import pixelize as px  # noqa: E402
import build_reading as br  # noqa: E402

F = 3
FONT = ImageFont.truetype(os.path.join(HERE, "Silkscreen-Regular.ttf"), 8)
BIG = ImageFont.truetype(os.path.join(HERE, "Silkscreen-Regular.ttf"), 16)
INK = px.OUTLINE
GREY = (0x6d, 0x66, 0x70)
HX = px.HEX
FILL = {"red": HX("#f3c6c4"), "blue": HX("#c9d6f2"), "cream": HX("#f7e7b4"),
        "green": HX("#cfe6bd"), "purple": HX("#ddd0ec"), "plain": px.BG}
EDGE = {"red": HX("#9c1b2c"), "blue": HX("#2f4c99"), "cream": HX("#c99a1e"),
        "green": HX("#3f7d4a"), "purple": HX("#5b3a7a"), "plain": INK}


def canvas(w, h):
    im = Image.new("RGB", (w, h), px.BG)
    d = ImageDraw.Draw(im)
    d.fontmode = "1"
    return im, d


def text_lines(text, width, font=FONT):
    return br.wrap(text, width) if font is FONT else [text.upper()]


def box(d, x, y, w, title, body, colour):
    """A titled box; returns its height. Title in the colour's dark tone, body in ink."""
    lines = br.wrap(body, w - 8) if body else []
    lines = [l for l in _wrap_all(body, w - 8)] if body else []
    h = 6 + 7 + (2 + 7 * len(lines) if lines else 0) + 3
    d.rectangle((x, y, x + w - 1, y + h - 1), fill=FILL[colour], outline=INK)
    d.text((x + 4, y + 4 - 4 + 1), title.upper(), font=FONT, fill=EDGE[colour])
    for i, l in enumerate(lines):
        d.text((x + 4, y + 13 + 7 * i - 4 + 1), l, font=FONT, fill=INK)
    return h


def _wrap_all(text, width):
    words, lines, cur = text.upper().split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if cur and FONT.getlength(t) > width:
            lines.append(cur)
            cur = w
        else:
            cur = t
    if cur:
        lines.append(cur)
    return lines


def arrow(d, pts, colour=INK):
    """A 1-px polyline with a 5-px pixel arrowhead at the last point."""
    for a, b in zip(pts, pts[1:]):
        d.line((a, b), fill=colour, width=1)
    (x0, y0), (x1, y1) = pts[-2], pts[-1]
    dx, dy = np.sign(x1 - x0), np.sign(y1 - y0)
    if dx and not dy:
        for i in range(1, 4):
            d.line((x1 - dx * i, y1 - i, x1 - dx * i, y1 + i), fill=colour)
    elif dy and not dx:
        for i in range(1, 4):
            d.line((x1 - i, y1 - dy * i, x1 + i, y1 - dy * i), fill=colour)
    else:
        d.rectangle((x1 - 1, y1 - 1, x1 + 1, y1 + 1), fill=colour)


def credit(im, d, text):
    lines = _wrap_all(text, im.width - 8)
    W, H = im.size
    out = Image.new("RGB", (W, H + 7 * len(lines) + 4), px.BG)
    out.paste(im, (0, 0))
    d = ImageDraw.Draw(out)
    d.fontmode = "1"
    for i, l in enumerate(lines):
        d.text((4, H + 7 * i - 4 + 1), l, font=FONT, fill=GREY)
    return out


def icon(fig, crop, height, leaders=True, paint=()):
    """A pixelated cut of a figure, text wiped, about `height` art px tall."""
    img = Image.open(os.path.join(REPO, "figs", fig + ".jpg")).convert("RGB").crop(tuple(crop))
    rgb = np.ascontiguousarray(np.asarray(img))
    labs = br.ocr_labels(img)
    gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    tm = np.zeros(gray.shape, np.uint8)
    for lb in labs:
        x0, y0, x1, y1 = lb["box"]
        cv2.rectangle(tm, (x0 - 2, y0 - 2), (x1 + 2, y1 + 2), 255, -1)
    boxm = cv2.dilate(tm, np.ones((5, 5), np.uint8)) > 0
    paper = boxm & (cv2.medianBlur(rgb, 21).min(-1) > 225)
    rgb = rgb.copy()
    rgb[paper] = 255
    glyph = (boxm & (gray < 165) & ~paper).astype(np.uint8) * 255
    for x0, y0, x1, y1 in paint:                    # parts of the drawing that aren't the point here
        cv2.rectangle(glyph, (x0, y0), (x1, y1), 255, -1)
    rgb = cv2.inpaint(rgb, cv2.dilate(glyph, np.ones((3, 3), np.uint8)), 5, cv2.INPAINT_TELEA)
    k = height * F / img.height
    big = Image.fromarray(rgb).resize((max(F, round(img.width * k)), round(img.height * k)), Image.LANCZOS)
    small, _ = px.pixelize(big, F, 1, leaders=leaders, merge=6)
    art = Image.fromarray(px.to_rgb(small))
    # trim background margins
    a = np.asarray(art)
    m = (a != np.array(px.BG)).any(-1)
    ys, xs = np.nonzero(m)
    return art.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)) if len(xs) else art


# ---------- the pictures ---------------------------------------------------------------------

def home_loop():
    """Negative feedback loop for body temperature (OpenStax A&P 2e, section 1.5)."""
    W, H = 384, 220
    im, d = canvas(W, H)
    bw = 124
    steps = [
        ("1 stimulus", "body temperature rises above normal", "red", (130, 6)),
        ("2 sensor", "nerve cells in the skin and brain sense the rise", "cream", (254, 62)),
        ("3 control center", "hypothalamus in the brain", "purple", (254, 140)),
        ("4 effector", "sweat glands make sweat; skin blood vessels widen", "blue", (6, 140)),
        ("5 response", "heat leaves the body; temperature falls back to normal", "green", (6, 52)),
    ]
    hs = []
    for t, b, c, (x, y) in steps:
        hs.append(box(d, x, y, bw, t, b, c))
    (x1, y1), (x2, y2), (x3, y3), (x4, y4), (x5, y5) = [s[3] for s in steps]
    h1, h2, h3, h4, h5 = hs
    arrow(d, [(x1 + bw, y1 + h1 // 2), (x2 + bw // 2, y1 + h1 // 2), (x2 + bw // 2, y2 - 1)])
    arrow(d, [(x2 + bw // 2, y2 + h2), (x3 + bw // 2, y3 - 1)])
    ym = y3 + min(h3, h4) // 2
    arrow(d, [(x3 - 1, ym), (x4 + bw + 1, ym)])
    arrow(d, [(x4 + bw // 2, y4), (x5 + bw // 2, y5 + h5 + 1)])
    arrow(d, [(x5 + bw // 2, y5), (x5 + bw // 2, y1 + h1 // 2), (x1 - 1, y1 + h1 // 2)])
    # the loop's name in the middle
    label = ["NEGATIVE", "FEEDBACK"]
    for i, l in enumerate(label):
        tw = BIG.getlength(l)
        d.text(((W - tw) // 2, 84 + 14 * i - 7), l, font=BIG, fill=EDGE["red"])
    d.text(((W - FONT.getlength("THE RESPONSE UNDOES THE STIMULUS")) // 2, 116 - 4 + 1),
           "THE RESPONSE UNDOES THE STIMULUS", font=FONT, fill=GREY)
    bottom = max(y3 + h3, y4 + h4) + 6
    im = im.crop((0, 0, W, bottom))
    return credit(im, d, "Based on OpenStax Anatomy and Physiology 2e, section 1.5 (negative feedback)")


def levels_strip():
    """Six levels of organization, each with a pixelated cut of a real OpenStax figure."""
    cuts = [
        ("chemical", "atoms join into molecules (water)", ("2.10", (60, 495, 245, 668))),
        ("cellular", "the smallest living unit", ("3.36", (126, 893, 244, 1012))),
        ("tissue", "similar cells working together", ("4.6", (102, 549, 279, 705))),
        ("organ", "tissues joined into one structure (stomach)", ("23.15", (300, 12, 960, 620))),
        ("organ system", "organs with one job (digestive system)", ("23.2", (160, 40, 690, 1080))),
        ("organism", "the whole living person", ("1.13", (455, 0, 790, 841))),
    ]
    cell_w, icon_h = 104, 84
    W = cell_w * 3 + 8
    im, d = canvas(W, 2 * (icon_h + 46) + 8)
    for i, (name, note, (fig, crop, *paint)) in enumerate(cuts):
        col, row = i % 3, i // 3
        x0, y0 = 4 + col * cell_w, 4 + row * (icon_h + 46)
        ic = icon(fig, crop, icon_h - 8, leaders=fig != "2.10", paint=paint[0] if paint else ())
        if ic.width > cell_w - 12:
            k = (cell_w - 12) / ic.width
            ic = ic.resize((max(1, int(ic.width * k)), max(1, int(ic.height * k))), Image.NEAREST)
        im.paste(ic, (x0 + (cell_w - ic.width) // 2, y0 + (icon_h - ic.height) // 2))
        d.text((x0 + 4, y0 + icon_h + 2 - 4 + 1), f"{i + 1} {name.upper()}", font=FONT, fill=INK)
        for j, l in enumerate(_wrap_all(note, cell_w - 10)[:3]):
            d.text((x0 + 4, y0 + icon_h + 11 + 7 * j - 4 + 1), l, font=FONT, fill=GREY)
        if col < 2:
            ax = x0 + cell_w - 4
            arrow(d, [(ax - 6, y0 + icon_h // 2), (ax + 2, y0 + icon_h // 2)])
    return credit(im, d, "Pictures adapted from OpenStax Anatomy and Physiology 2e, figs 2.10, 3.29, 4.6, 23.15, 23.2, 1.13, CC BY 4.0")


BUILDERS = {"ch1-home-p1": home_loop, "ch1-lvl-p1": levels_strip}
# more idea pictures live in tools/pixel/concepts/batch_N.py, each with its own BUILDERS dict;
# they can use canvas, box, arrow, credit, icon and the fonts from this module
for _f in sorted(__import__("glob").glob(os.path.join(HERE, "concepts", "batch_*.py"))):
    import importlib.util as _u
    _spec = _u.spec_from_file_location(os.path.basename(_f)[:-3], _f)
    _mod = _u.module_from_spec(_spec)
    _spec.loader.exec_module(_mod)
    BUILDERS.update(_mod.BUILDERS)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", default=",".join(BUILDERS))
    ap.add_argument("--out", default=os.path.join(REPO, "figs", "readings"))
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    for pid in a.ids.split(","):
        im = BUILDERS[pid]()
        im = im.resize((im.width * F, im.height * F), Image.NEAREST)
        im.save(os.path.join(a.out, pid + ".png"))
        print(pid, im.size)


if __name__ == "__main__":
    main()
