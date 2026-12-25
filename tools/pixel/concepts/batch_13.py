import os, sys
import cv2
import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_concept import canvas, box, arrow, credit, FONT, INK, GREY, FILL, EDGE, px
from batch_11 import cut, soft, text, point, finish, CC, BASED

RED, BLUE = EDGE["red"], EDGE["blue"]


def despeckle(art, least):
    """Drop the loose crumbs (leader ends, letter bits) left around a cut."""
    a = np.array(art)
    ink = (np.abs(a.astype(np.int16) - np.int16(px.BG)).max(-1) > 6).astype(np.uint8)
    n, cc, st, _ = cv2.connectedComponentsWithStats(ink, connectivity=8)
    a[np.isin(cc, [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] < least])] = px.BG
    return Image.fromarray(a)


def placed(im, d, art, ox, oy, crop, labels):
    """Paste a cut and label it: (text, text x, text y, width, point in figure px)."""
    im.paste(art, (ox, oy))
    k = art.width / (crop[2] - crop[0])
    for s, x, y, w, (fx, fy) in labels:
        to = (ox + round((fx - crop[0]) * k), oy + round((fy - crop[1]) * k))
        start = (min(x + round(FONT.getlength(s)), x + w) + 2 if x < to[0] else x - 2, y + 2)
        point(d, start, to)
        text(d, (x, y), s, INK, w)


def cycle():
    im, d = canvas(420, 410)
    hearts = [(149, 281, 280, 441), (514, 210, 647, 367), (508, 433, 636, 595), (267, 497, 401, 657)]
    phases = [("1 filling", "AV valves open, semilunar valves closed", (146, 4), 0),
              ("2 isovolumic contraction", "all valves closed", (290, 146), 1),
              ("3 ventricular ejection", "semilunar valves open, AV valves closed", (146, 288), 2),
              ("4 isovolumic relaxation", "all valves closed", (2, 146), 3)]
    for name, valves, (x, y), i in phases:
        art = soft("19.27", list(hearts[i]), 66)
        a = np.array(art).astype(np.int16)
        r, g, b = a[..., 0], a[..., 1], a[..., 2]
        a[((g >= r - 4) & (g > b + 18)) | (b > r + 40)] = px.BG      # the wheel's green field and arrows
        im.paste(despeckle(Image.fromarray(a.astype(np.uint8)), 90), (x + 31, y))
        text(d, (x + 64, y + 86), name, RED, 160, True)
        text(d, (x + 64, y + 96), valves, INK, 126, True)
    for a, b, c in (((250, 40), (340, 70), (354, 138)), ((354, 262), (340, 330), (250, 340)),
                    ((170, 340), (80, 330), (66, 262)), ((66, 138), (80, 70), (170, 40))):
        d.line([a, b, c], fill=BLUE)
        u = np.subtract(c, b) / np.hypot(*np.subtract(c, b))
        n = np.array([-u[1], u[0]])
        d.polygon([tuple(c + u * 3), tuple(c - u * 4 + n * 4), tuple(c - u * 4 - n * 4)], fill=BLUE)
    for s, note, (x, y) in (("LUB", "1st sound: AV valves close", (322, 26)),
                            ("DUB", "2nd sound: semilunar valves close", (8, 330))):
        d.rectangle((x, y, x + 90, y + 40), fill=FILL["cream"], outline=INK)
        text(d, (x + 45, y + 5), s, RED, 80, True)
        text(d, (x + 45, y + 16), note, INK, 86, True)
    text(d, (210, 186), "one cardiac cycle", GREY, 90, True)
    text(d, (210, 200), "systole: contracting  diastole: relaxing", GREY, 100, True)
    return finish(im, d, 396, CC + "fig 19.27, CC BY 4.0")


def output():
    im, d = canvas(400, 252)

    def dial(cx, cy, angle, colour):
        d.pieslice((cx - 30, cy - 30, cx + 30, cy + 30), 180, 360, fill=FILL[colour], outline=INK)
        for a in range(180, 361, 30):
            c, s = np.cos(np.radians(a)), np.sin(np.radians(a))
            d.line((cx + 24 * c, cy + 24 * s, cx + 29 * c, cy + 29 * s), fill=INK)
        c, s = np.cos(np.radians(angle)), np.sin(np.radians(angle))
        d.line((cx, cy, cx + 22 * c, cy + 22 * s), fill=INK, width=2)
        d.ellipse((cx - 3, cy - 3, cx + 3, cy + 3), fill=EDGE[colour], outline=INK)

    for cx, name, note, effect, colour, a in (
            (68, "preload", "stretch from filling (Frank-Starling)", "more raises stroke volume", "blue", 310),
            (200, "contractility", "strength of squeeze at any stretch", "more raises stroke volume", "red", 320),
            (332, "afterload", "pressure the ventricle pushes against", "more LOWERS stroke volume", "purple", 235)):
        dial(cx, 38, a, colour)
        text(d, (cx, 46), name, EDGE[colour], 126, True)
        text(d, (cx, 58), note, INK, 112, True)
        text(d, (cx, 80), effect, GREY, 124, True)
        arrow(d, [(cx, 98), (cx, 106), (200 + (cx - 200) // 4, 122)])
    box(d, 132, 124, 136, "stroke volume", "blood per beat: EDV minus ESV, about 70 mL", "cream")
    y = 186
    box(d, 8, y, 112, "stroke volume", "about 70 mL per beat", "cream")
    text(d, (134, y + 14), "x", INK)
    box(d, 148, y, 100, "heart rate", "about 75 beats per minute", "blue")
    text(d, (262, y + 14), "=", INK)
    box(d, 278, y, 114, "cardiac output", "about 5 liters per minute", "red")
    return finish(im, d, 228, BASED + "section 19.4")


def pressure():
    im, d = canvas(440, 270)
    base, k = 190, 1.4                       # y of 0 mm Hg, art px per mm Hg
    Y = lambda v: round(base - k * v)
    names = ["aorta", "elastic arteries", "muscular arteries", "arteri- oles", "capil- laries", "venules", "veins", "venae cavae"]
    X = lambda i: 46 + i * 48                # left edge of band i
    for v in range(0, 121, 20):
        d.line((44, Y(v), 46, Y(v)), fill=INK)
        d.line((47, Y(v), 430, Y(v)), fill=(0xe8, 0xe0, 0xd6))
        text(d, (30, Y(v) - 2), str(v), INK, 20, True)
    d.line((46, Y(125), 46, base, 432, base), fill=INK)
    text(d, (4, 2), "mm Hg", INK)
    for i, n in enumerate(names):
        d.line((X(i), base, X(i), base + 3), fill=INK)
        text(d, (X(i) + 24, base + 8), n, INK, 46, True)
    xs = [X(0), X(1) + 24, X(2) + 24, X(3), X(3) + 24, X(4)]
    top = lambda x: np.interp(x, xs, [115, 119, 112, 98, 72, 40])
    bot = lambda x: np.interp(x, xs, [78, 77, 75, 68, 56, 40])
    wave = []
    for x in range(X(0), X(4) + 1):
        hi, lo = top(x), bot(x)
        wave.append((x, Y((hi + lo) / 2 + (hi - lo) / 2 * np.cos((x - X(0)) / 17 * 2 * np.pi))))
    for f in (top, bot):
        d.line([(x, Y(f(x))) for x in range(X(0), X(4) + 1)], fill=GREY)
    d.line(wave, fill=RED, width=2)
    d.line([(X(4), Y(40)), (X(4) + 16, Y(27)), (X(5), Y(18))], fill=EDGE["purple"], width=2)
    d.line([(X(5), Y(18)), (X(5) + 24, Y(14)), (X(6), Y(12)), (X(7), Y(8)), (X(7) + 30, Y(5)), (X(8), Y(1))],
           fill=BLUE, width=2)
    for s, x, y, p in (("systolic", 180, Y(132), (X(2) + 6, Y(top(X(2) + 6)))),
                       ("diastolic", 110, Y(52), (X(2), Y(bot(X(2))))),
                       ("the two lines merge at the arterioles", 290, Y(92), (X(4) - 4, Y(43)))):
        point(d, (x + min(60, round(FONT.getlength(s)) // 2), (y + 14 if len(s) > 20 else y + 5) if y < p[1] else y - 2), p)
        text(d, (x, y), s, INK, 130)
    text(d, (288, Y(48)), "pressure keeps falling to near zero", BLUE, 140)
    return finish(im, d, 224, CC + "fig 20.10, CC BY 4.0 (redrawn)")


def exchange():
    im, d = canvas(420, 222)
    y0, y1 = 82, 126
    for x in range(40, 381):
        t = (x - 40) / 340
        a, b = np.array([0xe0, 0x60, 0x58]), np.array([0x5a, 0x74, 0xb8])
        d.line((x, y0, x, y1), fill=tuple(int(v) for v in (a * (1 - t) + b * t)))
    d.line((40, y0, 380, y0), fill=INK)
    d.line((40, y1, 380, y1), fill=INK)
    for x in range(72, 380, 34):
        d.line((x, y0 - 1, x, y0 + 2), fill=INK)
        d.line((x, y1 - 2, x, y1 + 1), fill=INK)
    arrow(d, [(150, 104), (270, 104)], px.BG)
    text(d, (210, 108), "blood flow", px.BG, 90, True)
    text(d, (4, 68), "arterial end", RED, 90)
    text(d, (356, 68), "venous end", BLUE, 90)
    k = 1.1                                  # arrow length per mm Hg
    for cx, chp, net, what, colour in ((105, 35, "net +10 mm Hg", "fluid leaves: filtration", "red"),
                                       (315, 18, "net -7 mm Hg", "fluid returns: reabsorption", "blue")):
        x = cx - 28                          # CHP pushes out of the capillary
        arrow(d, [(x, y0 - 2), (x, y0 - 2 - round(chp * k))], RED)
        arrow(d, [(x + 1, y0 - 2), (x + 1, y0 - 2 - round(chp * k))], RED)
        text(d, (x, y0 - 14 - round(chp * k)), "CHP %d" % chp, RED, 60, True)
        x = cx + 28                          # BCOP pulls back in
        arrow(d, [(x, y0 - 2 - round(25 * k)), (x, y0 - 2)], EDGE["purple"])
        arrow(d, [(x + 1, y0 - 2 - round(25 * k)), (x + 1, y0 - 2)], EDGE["purple"])
        text(d, (x, y0 - 14 - round(25 * k)), "BCOP 25", EDGE["purple"], 60, True)
        d.rectangle((cx - 86, 138, cx + 86, 166), fill=FILL[colour], outline=INK)
        text(d, (cx, 143), net, EDGE[colour], 168, True)
        text(d, (cx, 154), what, INK, 170, True)
    text(d, (210, 176), "CHP, capillary hydrostatic pressure, pushes fluid out. BCOP, blood colloid osmotic pressure, pulls it in. The little left behind goes to the lymphatics.", GREY, 390, True)
    return finish(im, d, 200, CC + "section 20.3, CC BY 4.0")


ARCH = [175, 40, 530, 715]
TRUNK = [172, 30, 695, 830]


def aorta():
    im, d = canvas(520, 400)
    art = despeckle(cut("20.28", TRUNK, 214), 40)
    placed(im, d, art, 196, 4, TRUNK, [
        ("thoracic aorta", 420, 108, 100, (475, 300)),
        ("celiac trunk", 420, 166, 100, (458, 432)),
        ("superior mesenteric", 420, 194, 100, (472, 478)),
        ("abdominal aorta", 420, 226, 100, (464, 540)),
        ("inferior mesenteric", 420, 258, 100, (472, 605)),
        ("renal artery", 110, 210, 90, (415, 484)),
        ("common iliac", 110, 282, 90, (412, 686))])
    inset = cut("20.25", ARCH, 84)
    d.rectangle((3, 3, 192, 172), outline=GREY)
    im.paste(inset, (58, 8))
    k = 84 / 355
    at = lambda fx, fy: (58 + round((fx - ARCH[0]) * k), 8 + round((fy - ARCH[1]) * k))
    for s, x, y, w, to in (("brachio- cephalic", 8, 34, 46, (318, 200)), ("ascend- ing aorta", 8, 96, 46, (312, 380)),
                           ("aortic arch", 148, 66, 44, (415, 262))):
        point(d, (x + 44 if x < 58 else x - 3, y + 2), at(*to))
        text(d, (x, y), s, INK, w)
    for i, s in enumerate(("3 branches of the arch:", "1 brachiocephalic trunk", "2 left common carotid",
                           "3 left subclavian")):
        text(d, (4, 302 + 11 * i), s, INK, 150)
    return finish(im, d, max(art.height + 8, 346), CC + "figs 20.28 and 20.25, CC BY 4.0")


def body():
    im, d = canvas(470, 860)
    head, arm, leg = [140, 20, 600, 840], [60, 58, 532, 890], [165, 40, 315, 780]
    a = despeckle(cut("20.26", head, 150), 12)
    placed(im, d, a, 80, 4, head, [
        ("internal carotid", 4, 120, 100, (343, 420)), ("external carotid", 236, 140, 90, (365, 440)),
        ("vertebral", 4, 196, 80, (328, 570)), ("common carotid", 236, 200, 90, (352, 600))])
    y = a.height + 14
    b = despeckle(cut("20.31", arm, 130), 25)
    placed(im, d, b, 84, y, arm, [
        ("subclavian", 222, y + 4, 90, (478, 93)), ("axillary", 4, y + 16, 70, (398, 146)),
        ("brachial", 4, y + 74, 70, (326, 325)), ("radial", 4, y + 138, 70, (212, 565)),
        ("ulnar", 190, y + 156, 60, (230, 628))])
    c = despeckle(cut("20.28", [172, 190, 695, 830], 170), 40)
    tc = [172, 190, 695, 830]
    placed(im, d, c, 222, y + 22, tc, [
        ("celiac trunk", 398, y + 60, 70, (458, 432)), ("superior mesenteric", 398, y + 84, 70, (472, 478)),
        ("renal", 398, y + 112, 70, (500, 488)), ("inferior mesenteric", 398, y + 138, 70, (472, 605)),
        ("common iliac", 398, y + 190, 70, (505, 700))])
    y += max(b.height, c.height + 22) + 10
    g = despeckle(cut("20.33", leg, 66), 12)
    placed(im, d, g, 200, y, leg, [
        ("common iliac", 280, y + 2, 90, (265, 84)), ("femoral", 280, y + 110, 90, (238, 290)),
        ("popliteal", 280, y + 170, 90, (240, 420)), ("dorsalis pedis", 280, y + 270, 90, (245, 662))])
    text(d, (4, 4), "head and neck", GREY, 70)
    text(d, (4, a.height + 8), "arm", GREY, 70)
    text(d, (398, a.height + 26), "trunk", GREY, 70)
    text(d, (110, y + 4), "leg (front)", GREY, 80)
    return finish(im, d, y + g.height + 4, CC + "figs 20.26, 20.31, 20.28 and 20.33, CC BY 4.0")


def walls():
    im, d = canvas(430, 220)
    EXT, MED, INTI = (0xc9, 0xd4, 0xdc), (0xd8, 0x70, 0x60), (0xf7, 0xe2, 0xc0)

    def ring(cx, cy, rx, ry, fill):
        d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=fill, outline=INK)
    for r, f in ((62, EXT), (50, MED), (28, INTI), (22, (0xa8, 0x30, 0x2c))):
        ring(74, 76, r, r, f)
    for (rx, ry), f in (((64, 56), EXT), ((49, 42), MED), ((43, 36), INTI), ((39, 32), (0x5a, 0x6c, 0xa8))):
        ring(352, 76, rx, ry, f)
    ring(352, 76, 39, 32, INTI)              # looking down on the closed valve: two cusps, one slit
    d.line((316, 76, 334, 79, 352, 80, 370, 79, 388, 76), fill=INK)
    ring(213, 76, 18, 18, INTI)
    ring(213, 76, 14, 14, px.BG)
    d.ellipse((209, 89, 219, 93), fill=(0x8a, 0x50, 0x90))
    for x, s, note, colour in ((74, "artery", "thick round wall, thickest layer is the media", "red"),
                               (213, "capillary", "wall one cell thick (endothelium)", "purple"),
                               (352, "vein", "thin wall, wide lumen, valve (seen closed); thickest layer is the externa", "blue")):
        text(d, (x, 146), s, EDGE[colour], 120, True)
        text(d, (x, 158), note, INK, 128, True)
    for s, y, a, b in (("tunica externa", 20, (108, 32), (312, 40)), ("tunica media", 38, (104, 45), (318, 52)),
                       ("tunica intima", 108, (92, 94), (322, 100))):
        w = round(FONT.getlength(s))
        x = 213 - w // 2
        point(d, (x - 2, y + 2), a)
        point(d, (x + w + 2, y + 2), b)
        text(d, (x, y), s, INK, 100)
    return finish(im, d, 196, BASED + "sections 20.1 and 20.3 (not to scale)")


def pump():
    crop = [35, 95, 690, 605]
    art = soft("20.15", crop, 320)
    im, d = canvas(340, art.height + 80)
    im.paste(art, (10, 4))
    k = 320 / 655
    y = art.height + 10
    for x, s, note in ((10 + round((165 - 35) * k), "muscles relaxed", "valves closed, blood waits in the segment"),
                       (10 + round((540 - 35) * k), "muscles contracted", "vein squeezed: upper valve opens, blood goes up, lower valve stays closed")):
        text(d, (x, y), s, RED, 150, True)
        text(d, (x, y + 11), note, INK, 140, True)
    return finish(im, d, y + 46, CC + "fig 20.15, CC BY 4.0")


BUILDERS = {"ch19-cyc-p1": cycle, "ch19-phys-p1": output, "ch20-flow-p1": pressure, "ch20-reg-p1": exchange,
            "ch20-art-p1": aorta, "ch20-art-p2": body, "ch20-str-p1": walls, "ch20-str-p2": pump}
