"""Batch 10 reading pictures: CSF and brain vesicles cut from OpenStax figures in keep mode, plus two
schematics (neural tube stages; spinal nerve roots and nerve sheaths)."""
import math, os, random, sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_concept import canvas, credit, FONT, INK, EDGE, px
from batch_7 import sheet, cut

SKIN, PLATE, CREST, NERVE, TISSUE = (0xc9, 0x9a, 0xc9), (0x8a, 0x4f, 0x9e), (0xe0, 0x7a, 0x30), \
    (0xe8, 0xac, 0x32), (0xf6, 0xe4, 0xcc)
OSX = "Drawn after OpenStax Anatomy and Physiology 2e, section "


def say(d, xy, text, fill=INK, mid=False):
    x, y = xy
    if mid:
        x -= FONT.getlength(text.upper()) // 2
    d.text((x, y), text.upper(), font=FONT, fill=fill)


def lead(d, a, b):
    d.line((a, b), fill=INK)
    d.rectangle((b[0] - 1, b[1] - 1, b[0], b[1]), fill=INK)


def meninges():
    return sheet([("Section through skull and brain", "13.17", (211, 68, 722, 390), 0.62,
                   [("dura mater", (656, 147)), ("arachnoid granulation", (512, 160)), ("dural sinus", (465, 186)),
                    ("arachnoid mater", (600, 175)), ("subarachnoid space (CSF)", (590, 196)),
                    ("pia mater", (590, 213))])], 1, "fig 13.17", margin=88)


def ventricles():
    return sheet([("Ventricles and CSF flow", "13.18", (170, 12, 815, 650), 0.62,
                   [("lateral ventricle", (598, 292)), ("third ventricle", (465, 342)),
                    ("cerebral aqueduct", (545, 368)), ("fourth ventricle", (580, 428)),
                    ("arrows: CSF flow", (678, 478))])], 1, "fig 13.18", margin=88)


def vesicles():
    k, y0, y1 = 0.72, 55, 296
    a, b = cut("13.3", (180, y0, 250, y1), k), cut("13.3", (598, y0, 702, y1), k)
    xa, xl, xb, xs, xr = 4, 58, 158, 238, 332
    im, d = canvas(432, b.height + 22)
    top = 16
    Y = lambda fy: top + round((fy - y0) * k)
    im.paste(a, (xa, top))
    im.paste(b, (xb, top))
    for x, t in ((40, "Three primary"), (196, "Five secondary"), (375, "Adult region")):
        say(d, (x, 2), t, EDGE["blue"], mid=True)
    for fy, t, u in ((147, "Prosencephalon", "(forebrain)"), (193, "Mesencephalon", "(midbrain)"),
                     (260, "Rhombencephalon", "(hindbrain)")):
        lead(d, (xl - 2, Y(fy)), (xa + round((216 - 180) * k), Y(fy)))
        say(d, (xl, Y(fy) - 7), t)
        say(d, (xl, Y(fy) + 2), u)
    for fy, name, adult in ((100, "Telencephalon", ["cerebrum"]),
                            (162, "Diencephalon", ["thalamus,", "hypothalamus"]),
                            (193, "Mesencephalon", ["midbrain"]), (240, "Metencephalon", ["pons, cerebellum"]),
                            (277, "Myelencephalon", ["medulla oblongata"])):
        lead(d, (xs - 2, Y(fy)), (xb + round((626 - 598) * k), Y(fy)))
        say(d, (xs, Y(fy) - 4), name)
        d.line((xs + FONT.getlength(name.upper()) + 3, Y(fy), xr - 3, Y(fy)), fill=EDGE["blue"])
        for i, l in enumerate(adult):
            say(d, (xr, Y(fy) - 4 * len(adult) + 9 * i), l, EDGE["blue"])
    return credit(im, d, "Adapted from OpenStax Anatomy and Physiology 2e, fig 13.3, CC BY 4.0")


def smooth(pts, n=12):
    """Catmull-Rom through the points."""
    p = [pts[0]] + pts + [pts[-1]]
    out = []
    for i in range(1, len(p) - 2):
        for s in range(n):
            t = s / n
            out.append(tuple(round(0.5 * (2 * p[i][j] + (p[i + 1][j] - p[i - 1][j]) * t +
                                          (2 * p[i - 1][j] - 5 * p[i][j] + 4 * p[i + 1][j] - p[i + 2][j]) * t * t +
                                          (3 * p[i][j] - p[i - 1][j] - 3 * p[i + 1][j] + p[i + 2][j]) * t ** 3), 1)
                             for j in (0, 1)))
    return out + [pts[-1]]


def band(d, pts, col, w=7):
    line = smooth(pts)
    for c, r in ((INK, w / 2 + 1), (col, w / 2)):
        for x, y in line:
            d.ellipse((x - r, y - r, x + r, y + r), fill=c)


def crest(d, cx, cy):
    for dx, dy in ((0, 0), (6, -2), (3, 5), (-4, 4)):
        d.ellipse((cx + dx - 3, cy + dy - 3, cx + dx + 2, cy + dy + 2), fill=CREST, outline=INK)


def tube():
    W, H, cw = 468, 118, 117
    im, d = canvas(W, H)
    for i, t in enumerate(("1. neural plate", "2. neural groove", "3. folds closing", "4. neural tube")):
        x = i * cw
        cx, y = x + cw // 2, 46
        say(d, (cx, 2), t, EDGE["blue"], mid=True)
        d.rectangle((x + 6, y, x + cw - 7, y + 50), fill=TISSUE)
        flat = lambda a, b: band(d, [(a, y), (b, y)], SKIN)
        if i == 0:
            flat(x + 9, cx - 28)
            flat(cx + 28, x + cw - 10)
            band(d, [(cx - 28, y), (cx, y), (cx + 28, y)], PLATE, 9)
        elif i == 1:
            d.polygon(smooth([(cx - 24, y - 9), (cx - 11, y + 9), (cx, y + 16), (cx + 11, y + 9), (cx + 24, y - 9)]),
                      fill=px.BG)
            band(d, [(x + 9, y), (cx - 36, y - 2), (cx - 24, y - 11)], SKIN)
            band(d, [(cx + 24, y - 11), (cx + 36, y - 2), (x + cw - 10, y)], SKIN)
            band(d, [(cx - 24, y - 11), (cx - 14, y + 7), (cx, y + 18), (cx + 14, y + 7), (cx + 24, y - 11)], PLATE, 9)
            crest(d, cx - 26, y - 10)
            crest(d, cx + 24, y - 10)
        elif i == 2:
            d.ellipse((cx - 17, y - 6, cx + 17, y + 30), fill=px.BG)
            band(d, [(x + 9, y), (cx - 24, y - 4), (cx - 7, y - 10)], SKIN)
            band(d, [(cx + 7, y - 10), (cx + 24, y - 4), (x + cw - 10, y)], SKIN)
            band(d, [(cx - 6, y - 7), (cx - 17, y + 4), (cx - 14, y + 23), (cx, y + 30), (cx + 14, y + 23),
                     (cx + 17, y + 4), (cx + 6, y - 7)], PLATE, 9)
            crest(d, cx - 14, y - 6)
            crest(d, cx + 11, y - 6)
        else:
            flat(x + 9, x + cw - 10)
            d.ellipse((cx - 18, y + 11, cx + 18, y + 45), fill=PLATE, outline=INK)
            d.ellipse((cx - 7, y + 21, cx + 7, y + 35), fill=px.BG, outline=INK)
            crest(d, cx - 29, y + 12)
            crest(d, cx + 26, y + 12)
    say(d, (cw * 3 + 2, 101), "neural crest cells", mid=False)
    for sx in (cw * 3 + cw // 2 - 29, cw * 3 + cw // 2 + 26):
        d.line((sx + 1, 64, cw * 3 + 44, 99), fill=INK)
    say(d, (cw * 2 + cw // 2, 101), "neural folds", mid=True)
    for side in (-1, 1):          # the folds are the raised edges about to meet, not the tube's floor
        mx = cw * 2 + cw // 2
        d.line((mx + side * 15, 46, mx + side * 27, 99), fill=INK)
    say(d, (8, 101), "ectoderm")
    lead(d, (24, 99), (20, 47))
    return credit(im, d, OSX + "13.1, CC BY 4.0")


def nerve():
    W, H = 452, 190
    im, d = canvas(W + 26, H)
    say(d, (118, 2), "Spinal cord cross-section (back at top)", EDGE["blue"], mid=True)
    say(d, (356, 2), "Nerve cut open", EDGE["blue"], mid=True)
    cx, cy = 62, 94
    d.ellipse((cx - 48, cy - 38, cx + 48, cy + 38), fill=(0xf8, 0xf2, 0xe6), outline=INK)
    half = [(2, -7), (12, -17), (22, -30), (26, -28), (18, -13), (15, -3), (28, 9), (32, 22), (21, 30), (9, 20),
            (2, 9)]
    d.polygon([(cx + x, cy + y) for x, y in half] + [(cx - x, cy + y) for x, y in half[::-1]],
              fill=(0xc4, 0xa8, 0x9c), outline=INK)
    d.ellipse((cx - 2, cy - 2, cx + 2, cy + 2), fill=px.BG, outline=INK)
    dorsal = [(cx + 26, cy - 28), (cx + 52, cy - 36), (cx + 78, cy - 26), (cx + 100, cy - 4)]
    ventral = [(cx + 23, cy + 25), (cx + 50, cy + 34), (cx + 78, cy + 24), (cx + 100, cy + 4)]
    band(d, dorsal, NERVE, 5)
    band(d, ventral, NERVE, 5)
    d.ellipse((cx + 63, cy - 39, cx + 87, cy - 21), fill=NERVE, outline=INK)
    band(d, [(cx + 99, cy), (cx + 130, cy + 2)], NERVE, 11)
    for text, at, to in (("dorsal root", (78, 40), (cx + 46, cy - 35)),
                         ("dorsal root ganglion", (112, 26), (cx + 76, cy - 33)),
                         ("ventral root", (96, 146), (cx + 56, cy + 32)),
                         ("spinal nerve", (152, 122), (cx + 118, cy + 3))):
        say(d, at, text)
        lead(d, (at[0] + 12, at[1] + (9 if at[1] < cy else -2)), to)
    nx, ny = 292, 100
    d.ellipse((nx - 62, ny - 62, nx + 62, ny + 62), fill=(0xf2, 0xd9, 0xb8), outline=INK)
    rnd = random.Random(7)
    for x, y, r in ((-25, -27, 24), (29, -22, 23), (-20, 30, 22), (30, 29, 21)):
        x, y = nx + x, ny + y
        d.ellipse((x - r, y - r, x + r, y + r), fill=(0xc9, 0x7f, 0x6a), outline=INK)
        d.ellipse((x - r + 4, y - r + 4, x + r - 4, y + r - 4), fill=(0xbf, 0xd8, 0xe8), outline=INK)
        for dy in range(-r + 8, r - 6, 9):
            for dx in range(-r + 8, r - 6, 9):
                if math.hypot(dx, dy) < r - 8:
                    d.ellipse((x + dx - 4, y + dy - 4, x + dx + 4, y + dy + 4), fill=(0xfb, 0xf3, 0xe6), outline=(0x8f, 0x7a, 0x6a))
                    d.ellipse((x + dx - 1, y + dy - 1, x + dx + 1, y + dy + 1), fill=NERVE, outline=INK)
    for text, y, to in (("epineurium: whole nerve", 40, (nx + 27, ny - 54)),
                        ("perineurium: fascicle", 72, (nx + 49, ny - 28)),
                        ("endoneurium: around each axon", 140, (nx + 35, ny + 33))):
        lines = text.split(": ")
        say(d, (362, y), lines[0])
        say(d, (362, y + 9), lines[1], EDGE["blue"])
        lead(d, (360, y + 4), to)
    return credit(im, d, OSX + "13.4, CC BY 4.0")


BUILDERS = {"ch13-csf-p1": meninges, "ch13-csf-p2": ventricles, "ch13-dev-p1": tube, "ch13-dev-p2": vesicles,
            "ch13-pns-p1": nerve}
