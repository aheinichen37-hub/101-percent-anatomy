"""Batch 7 reading pictures: panels cut from OpenStax figures in keep mode (keep_art.py), with the
reading's own terms as labels. Nothing anatomical is drawn here."""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from build_concept import canvas, credit, FONT, INK, EDGE, px, _wrap_all
from PIL import Image
import build_reading as br
import keep_art

CC = "Adapted from OpenStax Anatomy and Physiology 2e, "


def cut(fig, crop, k):
    x0, y0, x1, y1 = crop
    return Image.fromarray(keep_art.art(fig, crop, (round((x1 - x0) * k), round((y1 - y0) * k)), px.OUTLINE, px.BG))


def sheet(panels, cols, figs, margin=72):
    """panels: (title, fig, crop, scale, [(label, (figx, figy)), ...]). Labels sit in a right margin."""
    cells = []
    for title, fig, crop, k, labels in panels:
        art = cut(fig, crop, k)
        m = margin if labels else 0
        w = art.width + m
        lines = _wrap_all(title, w - 4) if title else []
        th = 8 * len(lines) + 4 if lines else 0
        items = [{"pt": (round((x - crop[0]) * k), round((y - crop[1]) * k) + th), "lines": _wrap_all(t, m - 8)}
                 for t, (x, y) in labels]
        h = max(art.height + th, sum(7 * len(i["lines"]) + 2 for i in items))
        cells.append((art, lines, th, items, w, h))
    rows = [cells[i:i + cols] for i in range(0, len(cells), cols)]
    colw = [max(r[c][4] for r in rows if c < len(r)) for c in range(cols)]
    rowh = [max(c[5] for c in r) for r in rows]
    W, H = sum(colw) + 8 * (cols + 1), sum(rowh) + 8 * len(rows) + 4
    im, d = canvas(W, H)
    y = 4
    for r, row in enumerate(rows):
        x = 8
        for c, (art, lines, th, items, w, h) in enumerate(row):
            ax = x + (colw[c] - w) // 2
            for i, l in enumerate(lines):
                d.text((ax + (art.width - FONT.getlength(l)) // 2, y + 8 * i - 2), l, font=FONT, fill=EDGE["blue"])
            im.paste(art, (ax, y + th))
            br.column(items, th, h)
            for it in items:
                tx, ty = ax + art.width + 6, y + it["y"]
                spot = (ax + it["pt"][0], y + it["pt"][1])
                d.line((tx - 2, ty + 3, *spot), fill=px.BG, width=3)
                d.line((tx - 2, ty + 3, *spot), fill=INK)
                d.rectangle((spot[0] - 1, spot[1] - 1, spot[0], spot[1]), fill=INK)
                for i, l in enumerate(it["lines"]):
                    d.text((tx, ty + 7 * i - 3), l, font=FONT, fill=INK)
            x += colw[c] + 8
        y += rowh[r] + 8
    return credit(im, d, CC + figs + ", CC BY 4.0")


def cls():
    return sheet([
        ("Fibrous: suture (synarthrosis)", "9.5", (25, 130, 245, 362), 0.9, []),
        ("Cartilaginous: intervertebral disc (amphiarthrosis)", "9.3", (20, 15, 415, 412), 0.55, []),
        ("Synovial: knee and its cavity (diarthrosis)", "9.19", (180, 40, 345, 350), 0.75, []),
    ], 3, "figs 9.3, 9.5 and 9.19")


def fib():
    return sheet([
        ("Suture", "9.5", (25, 130, 245, 362), 1.0, [("suture", (143, 180)), ("skull bone", (80, 240))]),
        ("Syndesmosis", "9.5", (468, 42, 560, 388), 1.0,
         [("ulna", (497, 225)), ("radius", (536, 237)), ("interosseous membrane", (512, 300))]),
        ("Gomphosis", "9.5", (692, 128, 872, 372), 1.2,
         [("tooth", (800, 170)), ("socket", (742, 270)), ("periodontal ligament", (826, 285))]),
    ], 3, "fig 9.5")


def mov():
    return sheet([
        ("Flexion (left) and extension (right)", "9.12", (20, 22, 600, 515), 0.55, []),
        ("Abduction and adduction", "9.12", (296, 590, 668, 1120), 0.52, []),
        ("Rotation: medial and lateral", "9.12", (755, 590, 926, 1120), 0.52, []),
        ("Pronation and supination", "9.13", (35, 25, 290, 470), 0.62, []),
        ("Dorsiflexion (up) and plantar flexion (down)", "9.13", (315, 25, 632, 470), 0.62, []),
        ("Inversion (left) and eversion (right)", "9.13", (634, 25, 946, 470), 0.62, []),
    ], 3, "figs 9.12 and 9.13")


def sel():
    return sheet([
        ("Front of the right knee", "9.19", (180, 462, 375, 805), 0.85,
         [("MCL", (357, 660)), ("LCL", (200, 690)), ("patellar ligament", (289, 720))]),
        ("Top of the tibia, inside the joint", "9.19", (730, 65, 1030, 290), 0.95,
         [("ACL", (868, 115)), ("lateral meniscus", (985, 190)), ("PCL", (857, 245)),
          ("medial meniscus", (772, 250))]),
    ], 2, "fig 9.19", margin=60)


def syn1():
    return sheet([
        ("A synovial joint (shoulder)", "9.16", (172, 20, 560, 460), 0.85,
         [("ligament", (338, 103)), ("bursa", (428, 147)), ("joint cavity", (335, 210)),
          ("synovial fluid", (318, 250)), ("articular capsule", (505, 232)),
          ("articular cartilage", (325, 290)), ("synovial membrane", (329, 368))]),
    ], 1, "fig 9.16", margin=84)


def syn2():
    return sheet([
        ("Pivot: C1 on C2 (neck)", "9.10", (112, 92, 362, 285), 0.6, []),
        ("Hinge: elbow", "9.10", (14, 395, 193, 692), 0.6, []),
        ("Condyloid: wrist", "9.10", (902, 415, 1098, 748), 0.55, []),
        ("Saddle: base of thumb", "9.10", (68, 848, 428, 1128), 0.52, []),
        ("Plane: between foot bones", "9.10", (700, 865, 1002, 1050), 0.6, []),
        ("Ball-and-socket: hip", "9.10", (842, 18, 975, 362), 0.55, []),
    ], 3, "fig 9.10")


def sarcomere():
    k, crop = 0.65, (25, 36, 815, 276)
    art = cut("10.10", crop, k)
    im, d = canvas(art.width + 82, art.height + 62)
    im.paste(art, (4, 14))
    d.text((4 + art.width // 2 - 34, 1), "ONE SARCOMERE", font=FONT, fill=EDGE["blue"])
    at = lambda x, y: (4 + round((x - crop[0]) * k), 14 + round((y - crop[1]) * k))
    for text, spot, y in (("Z-line", (692, 62), 18), ("thin filament", (640, 118), 60),
                          ("thick filament", (560, 153), 88), ("M-line", (424, 235), 150)):
        sx, sy = at(*spot)
        x = art.width + 14
        for i, l in enumerate(_wrap_all(text, 66)):
            d.text((x, y + 7 * i - 3), l, font=FONT, fill=INK)
        d.line((x - 2, y + 2, sx, sy), fill=px.BG, width=3)
        d.line((x - 2, y + 2, sx, sy), fill=INK)
        d.rectangle((sx - 1, sy - 1, sx, sy), fill=INK)
    # band brackets under the drawing, on the figure's own extents (fig px)
    def bracket(x0, x1, y, text):
        a, b = at(x0, 0)[0], at(x1, 0)[0]
        d.line((a, y - 4, a, y), fill=INK)
        d.line((b, y - 4, b, y), fill=INK)
        d.line((a, y, b, y), fill=INK)
        d.text(((a + b - FONT.getlength(text)) // 2, y), text, font=FONT, fill=INK)
    y0 = art.height + 20
    bracket(375, 458, y0, "H ZONE")
    bracket(225, 607, y0 + 17, "A BAND")
    bracket(610, 808, y0 + 17, "I BAND")
    bracket(31, 221, y0 + 17, "I BAND")
    return credit(im, d, CC + "fig 10.10, CC BY 4.0")


def muscle():
    return sheet([
        ("Whole muscle to fascicle", "10.3", (62, 48, 590, 281), 0.8,
         [("epimysium", (300, 77)), ("fascicle (in perimysium)", (540, 120)), ("tendon", (88, 112))]),
        ("Fascicle to fiber", "10.3", (135, 305, 575, 510), 0.8,
         [("perimysium", (392, 345)), ("endomysium", (540, 410)), ("muscle fiber", (470, 440))]),
        ("Fiber to myofibril", "10.3", (115, 572, 548, 798), 0.8, [("myofibril", (525, 683))]),
    ], 1, "fig 10.3", margin=78)


def bridge():
    return sheet([
        ("1. Myosin head binds actin", "10.11", (218, 46, 662, 325), 0.48, []),
        ("2. Power stroke: ADP and P released", "10.11", (218, 348, 662, 645), 0.48, []),
        ("3. ATP binds, head lets go", "10.11", (218, 675, 662, 968), 0.48, []),
        ("4. Head re-cocks. Calcium on troponin holds tropomyosin aside", "10.11", (218, 1002, 662, 1275), 0.48, []),
    ], 2, "fig 10.11")


def cardiac():
    return sheet([
        ("Cardiac muscle cells", "10.22", (18, 90, 520, 372), 0.55,
         [("intercalated disc", (463, 160))]),
        ("Inside an intercalated disc", "10.22", (602, 64, 878, 345), 0.55,
         [("desmosome", (708, 80)), ("gap junction", (838, 278))]),
        ("Smooth muscle cell, relaxed", "10.24", (10, 52, 490, 192), 0.55, [("dense body", (340, 112))]),
        ("Contracted", "10.24", (625, 70, 962, 190), 0.55, [("dense body", (767, 160))]),
    ], 2, "figs 10.22 and 10.24", margin=66)


def training():
    return sheet([
        ("Endurance: more capillaries, mitochondria and myoglobin", "10.3", (418, 62, 580, 226), 0.8, []),
        ("Resistance: bigger fibers (hypertrophy), same number", "10.3", (418, 62, 580, 226), 1.15, []),
    ], 2, "fig 10.3")


BUILDERS = {"ch9-cls-p1": cls, "ch9-fib-p1": fib, "ch9-mov-p1": mov, "ch9-sel-p1": sel,
            "ch9-syn-p1": syn1, "ch9-syn-p2": syn2, "ch10-str-p2": sarcomere, "ch10-str-p1": muscle,
            "ch10-con-p1": bridge, "ch10-cs-p1": cardiac, "ch10-ex-p1": training}
