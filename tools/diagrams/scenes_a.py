"""Scenes: body plan, membranes, tissues, skin, bone, joints, muscle."""
import math, random
from diagrams.svgdraw import Doc, P, INK, spline, blob, poly


def _ring(d, cx, cy, rx1, ry1, rx2, ry2, r, fill, **a):
    """Band between two ellipses (a membrane layer)."""
    def ell(rx, ry, rev=False):
        k = -1 if rev else 1
        return (f"M{cx + rx:.1f},{cy:.1f} A{rx:.1f},{ry:.1f} 0 1,{1 if k > 0 else 0} {cx - rx:.1f},{cy:.1f} "
                f"A{rx:.1f},{ry:.1f} 0 1,{1 if k > 0 else 0} {cx + rx:.1f},{cy:.1f} Z")
    d.path(ell(rx1, ry1) + " " + ell(rx2, ry2, True), r, fill=fill, fill_rule="evenodd", **a)


# ---------------------------------------------------------------------------------------------------------
def serous():
    """Fist-in-balloon: an organ pressed into a closed sac; outer wall = parietal, wall on organ = visceral."""
    d = Doc()
    # body wall behind
    d.rect(60, 60, 600, 600, fill=P["flesh"], rx=40, stroke="none")
    d.rect(110, 110, 500, 500, fill="#fff3ee", rx=30, stroke=INK)
    # sac: parietal layer outer wall, cavity, visceral layer on the organ
    d.ellipse(360, 360, 230, 210, ["parietal", "membrane"], fill=P["tissue"], stroke=INK, stroke_width=3)
    d.ellipse(360, 360, 214, 194, ["fluid"], fill=P["fluid"], stroke="none")
    d.ellipse(360, 375, 150, 132, ["visceral", "membrane"], fill=P["tissue"], stroke=INK, stroke_width=3)
    d.ellipse(360, 378, 136, 118, fill=P["organ"], stroke=INK)
    # the organ's vessels entering from below (the root)
    d.path("M330,490 L330,660 M390,490 L390,660", None, stroke=P["artery"], stroke_width=10)
    return d


def trunk():
    """Front (coronal) view of the trunk: pleurae around the lungs, pericardium around the heart, peritoneum."""
    d = Doc()
    d.shape([(170, 40), (550, 40), (610, 150), (620, 420), (600, 690), (120, 690), (100, 420), (110, 150)],
            fill=P["skin"], stroke=INK, stroke_width=3)
    d.shape([(190, 70), (530, 70), (580, 160), (590, 400), (570, 670), (150, 670), (130, 400), (140, 160)],
            fill="#fbe9e2", stroke=INK)
    # diaphragm
    d.path("M140,400 C220,330 300,370 360,380 C420,370 500,330 590,400", None, stroke=P["muscle"], stroke_width=12)
    for side in (-1, 1):
        cx = 360 + side * 125
        lung = [(cx - 70 * side * 0 - 60, 110), (cx + 55, 115), (cx + 75, 250), (cx + 70, 360), (cx - 70, 365),
                (cx - 85, 240)]
        lung = [(cx + (x - cx) * 1.0, y) for x, y in lung]
        outer = [(x + (x - cx) * 0.18, y + (y - 240) * 0.10) for x, y in lung]
        mid = [(x + (x - cx) * 0.09, y + (y - 240) * 0.05) for x, y in lung]
        d.shape(outer, ["parietal_pleura", "pleura"], fill=P["tissue"], stroke=INK, stroke_width=2.5)
        d.shape(mid, ["pleural_cavity"], fill=P["fluid"], stroke="none")
        d.shape([(x + (x - cx) * 0.035, y + (y - 240) * 0.02) for x, y in lung], ["visceral_pleura", "pleura"],
                fill=P["tissue"], stroke=INK, stroke_width=2.5)
        d.shape(lung, fill=P["lung"], stroke=INK)
    # heart in its sac
    d.ellipse(372, 300, 82, 70, ["pericardium", "parietal_pericardium"], fill=P["tissue"], stroke=INK, rot=-20)
    d.ellipse(372, 300, 72, 60, fill=P["fluid"], stroke="none", rot=-20)
    d.ellipse(375, 302, 62, 50, ["pericardium", "visceral_pericardium"], fill=P["tissue"], stroke=INK, rot=-20)
    d.ellipse(376, 303, 55, 43, fill=P["muscle"], stroke=INK, rot=-20)
    # abdominal cavity lined by peritoneum, organs wrapped
    d.path("M160,430 C250,395 300,410 360,415 C420,410 480,395 565,430 L560,650 L165,650 Z",
           ["parietal_peritoneum", "peritoneum"], fill=P["tissue"])
    d.path("M178,445 C255,415 305,428 360,432 C415,428 470,415 548,445 L544,634 L182,634 Z",
           ["peritoneal_cavity"], fill=P["fluid"], stroke="none")
    for cx, cy, rx, ry in [(270, 500, 70, 45), (450, 495, 75, 42), (300, 590, 85, 32), (455, 590, 70, 32)]:
        d.ellipse(cx, cy, rx + 9, ry + 9, ["visceral_peritoneum", "peritoneum"], fill=P["tissue"], stroke=INK)
        d.ellipse(cx, cy, rx, ry, fill=P["organ"], stroke=INK)
    return d


def cavities():
    """Side view of the body: dorsal (cranial + vertebral) and ventral (thoracic + abdominopelvic) cavities."""
    d = Doc()
    body = [(300, 40), (380, 45), (420, 120), (400, 175), (420, 200), (470, 260), (490, 400), (480, 520),
            (440, 600), (400, 690), (250, 690), (240, 600), (215, 470), (220, 320), (250, 210), (270, 180),
            (250, 120)]
    d.shape(body, fill=P["skin"], stroke=INK, stroke_width=3)
    # dorsal: cranial cavity + vertebral canal
    d.ellipse(330, 110, 62, 52, ["dorsal", "cranial"], fill="#f4e2c8", stroke=INK)
    d.shape([(282, 150), (300, 158), (288, 260), (276, 400), (272, 520), (262, 560), (248, 556), (256, 518),
             (262, 400), (272, 258)], ["dorsal", "vertebral"], fill="#f4e2c8", stroke=INK)
    # ventral: thoracic + abdominopelvic, diaphragm between
    d.shape([(320, 215), (420, 225), (455, 290), (455, 350), (320, 352), (305, 280)], ["ventral", "thoracic"],
            fill="#f8d2c8", stroke=INK)
    d.shape([(318, 368), (455, 366), (465, 470), (440, 560), (400, 600), (330, 596), (300, 520), (302, 430)],
            ["ventral", "abdominopelvic"], fill="#f8d2c8", stroke=INK)
    d.path("M305,360 C360,340 420,345 460,358", None, stroke=P["muscle"], stroke_width=8)
    return d


# ---------------------------------------------------------------------------------------------------------
def _cols(d, x0, x1, ytop, ybot, n, regs, fill=P["cyto"], goblet=None, nucy=None):
    w = (x1 - x0) / n
    for i in range(n):
        x = x0 + i * w
        r = list(regs)
        if goblet is not None and i == goblet:
            d.path(f"M{x+6:.0f},{ybot} L{x+4:.0f},{ytop+40} C{x-6:.0f},{ytop+5} {x+w+6:.0f},{ytop+5} "
                   f"{x+w-4:.0f},{ytop+40} L{x+w-6:.0f},{ybot} Z", r + ["goblet"], fill=fill)
            d.ellipse(x + w / 2, ytop + 48, w / 2 - 9, 38, ["goblet", "mucus"] + r, fill="#f6f1e6", stroke=INK,
                      stroke_width=1.6)
            d.ellipse(x + w / 2, ybot - 22, 9, 12, r + ["goblet"], fill=P["nuc"], stroke=INK, stroke_width=1.5)
            continue
        d.rect(x, ytop, w, ybot - ytop, r, fill=fill, stroke=INK, stroke_width=2)
        ny = nucy if nucy else (ytop + ybot) / 2 + (ybot - ytop) * 0.12
        d.ellipse(x + w / 2, ny, min(w * 0.28, 14), min((ybot - ytop) * 0.18, 20), r, fill=P["nuc"], stroke=INK,
                  stroke_width=1.5)


def epithelium(goblet=True):
    """Simple columnar epithelium on its basement membrane over connective tissue with a capillary."""
    d = Doc()
    d.rect(0, 0, 720, 190, fill="#fffaf2", stroke="none")
    d.rect(0, 430, 720, 290, ["ct"], fill=P["tissue"], stroke="none")
    for i in range(14):        # loose fibres
        y = 470 + (i * 37) % 230
        d.curve([(i * 60 - 40, y), (i * 60 + 20, y + 25), (i * 60 + 90, y - 10)], None, stroke="#d9a79a",
                stroke_width=3)
    d.path("M-10,640 C150,600 300,690 460,640 C560,610 650,650 730,630", None, stroke=P["artery"], stroke_width=26)
    d.path("M-10,640 C150,600 300,690 460,640 C560,610 650,650 730,630", None, stroke="#f1b5ad", stroke_width=12)
    _cols(d, 40, 680, 210, 410, 10, ["epi", "cells"], goblet=4 if goblet else None)
    d.path("M40,210 L680,210", ["apical", "polarity"], stroke=INK, stroke_width=3)
    for i in range(80):        # microvilli
        x = 44 + i * 8
        d.path(f"M{x},210 L{x},198", ["apical", "polarity"], stroke=INK, stroke_width=2)
    d.path("M40,410 L680,410", ["basal", "polarity"], stroke=INK, stroke_width=3)
    d.rect(30, 414, 660, 12, ["bm"], fill="#d7c7b9", stroke=INK, stroke_width=1.5)
    return d


def epi_types():
    """Six small panels of epithelium, each on a basement membrane."""
    d = Doc()
    boxes = {"ss": (30, 30), "sc": (260, 30), "scol": (490, 30), "strat": (30, 370), "pseudo": (260, 370),
             "trans": (490, 370)}
    for k, (x, y) in boxes.items():
        regs = []
        d.rect(x, y, 200, 320, None, fill="#fffaf2", stroke=P["gray2"], rx=12)
        base = y + 250
        d.rect(x + 8, base, 184, 60, None, fill=P["tissue"], stroke="none")
        d.path(f"M{x+8},{base+2} L{x+192},{base+2}", None, stroke="#cdb8a6", stroke_width=5)
        if k == "ss":
            for i in range(4):
                xx = x + 10 + i * 45
                d.path(f"M{xx},{base} C{xx+8},{base-12} {xx+37},{base-12} {xx+45},{base} Z", regs, fill=P["cyto"],
                       stroke=INK, stroke_width=1.8)
                d.ellipse(xx + 22, base - 6, 9, 4, regs, fill=P["nuc"], stroke=INK, stroke_width=1.2)
        elif k == "sc":
            for i in range(5):
                xx = x + 10 + i * 36
                d.rect(xx, base - 36, 36, 36, regs, fill=P["cyto"], stroke=INK, stroke_width=1.8)
                d.circle(xx + 18, base - 18, 8, regs, fill=P["nuc"], stroke=INK, stroke_width=1.2)
        elif k == "scol":
            for i in range(6):
                xx = x + 10 + i * 30
                d.rect(xx, base - 110, 30, 110, regs, fill=P["cyto"], stroke=INK, stroke_width=1.8)
                d.ellipse(xx + 15, base - 28, 7, 12, regs, fill=P["nuc"], stroke=INK, stroke_width=1.2)
        elif k == "strat":
            for row in range(5):
                h = 24 if row < 3 else 18
                yy = base - 30 - row * 26
                n = 5 + (row > 2)
                for i in range(n):
                    w = 184 / n
                    xx = x + 8 + i * w
                    if row < 3:
                        d.rect(xx, yy, w, 28, regs, fill=P["cyto"], stroke=INK, stroke_width=1.5)
                        d.circle(xx + w / 2, yy + 14, 6, regs, fill=P["nuc"], stroke=INK, stroke_width=1)
                    else:
                        d.ellipse(xx + w / 2, yy + 18, w / 2, 7, regs, fill="#f5e4e8", stroke=INK, stroke_width=1.2)
                        d.ellipse(xx + w / 2, yy + 18, 6, 2.5, regs, fill=P["nuc"], stroke="none")
        elif k == "pseudo":
            rnd = random.Random(3)
            for i in range(6):
                xx = x + 10 + i * 30
                d.path(f"M{xx},{base} L{xx},{base-150} L{xx+30},{base-150} L{xx+30},{base} Z", regs, fill=P["cyto"],
                       stroke=INK, stroke_width=1.8)
                d.ellipse(xx + 15, base - rnd.choice([30, 60, 95, 45, 110, 75]), 7, 11, regs, fill=P["nuc"],
                          stroke=INK, stroke_width=1.2)
                for c in range(5):
                    d.path(f"M{xx+3+c*6},{base-150} L{xx+3+c*6},{base-166}", regs, stroke=INK, stroke_width=1.5)
        elif k == "trans":
            for row in range(4):
                yy = base - 40 - row * 34
                n = 4 if row < 3 else 3
                for i in range(n):
                    w = 184 / n
                    xx = x + 8 + i * w
                    if row < 3:
                        d.ellipse(xx + w / 2, yy + 20, w / 2, 19, regs, fill=P["cyto"], stroke=INK, stroke_width=1.5)
                        d.circle(xx + w / 2, yy + 20, 7, regs, fill=P["nuc"], stroke=INK, stroke_width=1)
                    else:
                        d.path(f"M{xx},{yy+40} C{xx},{yy} {xx+w},{yy} {xx+w},{yy+40} Z", regs, fill=P["cyto"],
                               stroke=INK, stroke_width=1.5)
                        d.circle(xx + w / 2, yy + 26, 8, regs, fill=P["nuc"], stroke=INK, stroke_width=1)
    for k, (x, y) in boxes.items():
        d.rect(x, y, 200, 320, [k] + (["simple"] if k in ("ss", "sc", "scol") else []), rx=12, tint=True)
    return d


def glands():
    """Left: exocrine gland with a duct to the surface. Right: endocrine gland, cells around a capillary."""
    d = Doc()
    d.rect(0, 0, 720, 110, fill="#fffaf2", stroke="none")
    d.rect(0, 110, 720, 610, fill=P["tissue"], stroke="none")
    _cols(d, 0, 720, 110, 160, 24, [], fill=P["cyto"], nucy=135)
    # exocrine: duct + secretory acinus
    d.path("M190,160 L190,420 M230,160 L230,420", ["exocrine"], stroke=INK, stroke_width=3)
    d.rect(190, 150, 40, 270, ["exocrine"], fill=P["gland"], stroke="none")
    d.rect(200, 150, 20, 280, None, fill="#fff3d8", stroke="none")
    for a in range(10):
        ang = 2 * math.pi * a / 10
        cx, cy = 210 + 85 * math.cos(ang), 520 + 85 * math.sin(ang)
        d.circle(cx, cy, 38, ["exocrine"], fill=P["gland"], stroke=INK, stroke_width=2)
        d.circle(cx + 12 * math.cos(ang), cy + 12 * math.sin(ang), 10, ["exocrine"], fill=P["nuc"], stroke=INK,
                 stroke_width=1.2)
    d.circle(210, 520, 40, None, fill="#fff3d8", stroke=INK, stroke_width=2)
    d.path("M210,480 L210,430", None, stroke="#fff3d8", stroke_width=18)
    for y in (180, 260, 340, 420):
        d.circle(210, y, 6, None, fill=P["yellow"], stroke=INK, stroke_width=1)
    # endocrine: cluster of cells, no duct, capillary through it
    for a in range(9):
        ang = 2 * math.pi * a / 9
        cx, cy = 520 + 95 * math.cos(ang), 470 + 95 * math.sin(ang)
        d.circle(cx, cy, 44, ["endocrine"], fill=P["gland"], stroke=INK, stroke_width=2)
        d.circle(cx, cy, 11, ["endocrine"], fill=P["nuc"], stroke=INK, stroke_width=1.2)
    d.path("M400,700 C470,600 560,560 640,330 C660,280 690,250 730,240", None, stroke=P["artery"], stroke_width=26)
    d.path("M400,700 C470,600 560,560 640,330 C660,280 690,250 730,240", None, stroke="#f1b5ad", stroke_width=12)
    for x, y in [(560, 520), (600, 430), (470, 610)]:
        d.circle(x, y, 6, None, fill=P["yellow"], stroke=INK, stroke_width=1)
    return d


# ---------------------------------------------------------------------------------------------------------
def _tissue_panel(d, kind, x, y, w, h, regs):
    """A small square of one connective tissue."""
    rnd = random.Random(hash(kind) % 1000)
    clip = f"clip{kind}"
    d.defs.append(f'<clipPath id="{clip}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14"/></clipPath>')
    g = dict(clip_path=f"url(#{clip})")
    bg = {"areolar": "#fbeef0", "adipose": "#fbeef0", "reticular": "#f8eef2", "dreg": "#f6dcdc",
          "dirreg": "#f6dcdc", "fibro": "#eef2ef", "hyaline": "#e4eef0", "blood": P["plasma"],
          "mesen": "#f3eef4"}[kind]
    d.rect(x, y, w, h, regs, fill=bg, rx=14, stroke=INK, stroke_width=2.5)
    if kind == "areolar":
        for i in range(9):
            x0, y0 = x + rnd.uniform(0, w), y + rnd.uniform(0, h)
            d.curve([(x0, y0), (x0 + rnd.uniform(-60, 60), y0 + rnd.uniform(-60, 60)),
                     (x0 + rnd.uniform(-90, 90), y0 + rnd.uniform(-90, 90))], regs, stroke="#d58a8a", stroke_width=4,
                    **g)
        for i in range(10):
            x0, y0 = x + rnd.uniform(10, w - 10), y + rnd.uniform(10, h - 10)
            d.line([(x0, y0), (x0 + rnd.uniform(-70, 70), y0 + rnd.uniform(-70, 70))], regs, stroke="#7d5a7a",
                   stroke_width=1.5, **g)
        for i in range(4):
            d.ellipse(x + rnd.uniform(25, w - 25), y + rnd.uniform(25, h - 25), 14, 6, regs, fill=P["nuc"],
                      stroke=INK, stroke_width=1, rot=rnd.uniform(0, 180))
    elif kind == "adipose":
        for i in range(4):
            for j in range(4):
                cx, cy = x + 22 + i * (w - 44) / 3 + rnd.uniform(-6, 6), y + 22 + j * (h - 44) / 3 + rnd.uniform(-6, 6)
                d.shape(blob(cx, cy, 30, 28, 8, 0.12, i * 7 + j), regs, fill="#fffbea", stroke=INK, stroke_width=2,
                        **g)
                d.ellipse(cx + 22, cy - 12, 6, 3, regs, fill=P["nuc"], stroke="none", **g)
    elif kind == "reticular":
        for i in range(14):
            x0, y0 = x + rnd.uniform(0, w), y + rnd.uniform(0, h)
            d.curve([(x0, y0), (x0 + rnd.uniform(-50, 50), y0 + rnd.uniform(-50, 50)),
                     (x0 + rnd.uniform(-80, 80), y0 + rnd.uniform(-80, 80))], regs, stroke="#3a2e3a", stroke_width=2,
                    **g)
        for i in range(10):
            d.circle(x + rnd.uniform(15, w - 15), y + rnd.uniform(15, h - 15), 9, regs, fill=P["nuc"], stroke=INK,
                     stroke_width=1, **g)
    elif kind == "dreg":
        for i in range(9):
            yy = y + 12 + i * (h - 24) / 8
            d.curve([(x - 10, yy), (x + w * 0.3, yy + 4), (x + w * 0.6, yy - 4), (x + w + 10, yy + 2)], regs,
                    stroke="#cf7f86", stroke_width=9, **g)
            if i % 2:
                d.ellipse(x + rnd.uniform(30, w - 30), yy + 8, 14, 3.5, regs, fill=P["nuc"], stroke="none", **g)
    elif kind == "dirreg":
        for i in range(16):
            x0, y0 = x + rnd.uniform(0, w), y + rnd.uniform(0, h)
            a = rnd.uniform(0, math.pi)
            d.curve([(x0 - 60 * math.cos(a), y0 - 60 * math.sin(a)), (x0, y0 + rnd.uniform(-10, 10)),
                     (x0 + 60 * math.cos(a), y0 + 60 * math.sin(a))], regs, stroke="#cf7f86", stroke_width=8, **g)
        for i in range(4):
            d.ellipse(x + rnd.uniform(20, w - 20), y + rnd.uniform(20, h - 20), 10, 4, regs, fill=P["nuc"],
                      stroke="none", rot=rnd.uniform(0, 180), **g)
    elif kind in ("fibro", "hyaline"):
        if kind == "fibro":
            for i in range(7):
                yy = y + 15 + i * (h - 30) / 6
                d.curve([(x - 10, yy), (x + w / 2, yy + 6), (x + w + 10, yy - 4)], regs, stroke="#d9a0a6",
                        stroke_width=6, **g)
        pts = [(0.25, 0.25), (0.7, 0.3), (0.3, 0.72), (0.72, 0.75)] if kind == "hyaline" else \
            [(0.2, 0.2), (0.45, 0.2), (0.7, 0.55), (0.3, 0.8), (0.8, 0.85)]
        for px, py in pts:
            cx, cy = x + px * w, y + py * h
            d.ellipse(cx, cy, 20, 15, regs, fill="#f6fbfb", stroke=INK, stroke_width=1.8)
            d.ellipse(cx, cy, 13, 9, regs, fill="#b98fb8", stroke=INK, stroke_width=1)
            d.circle(cx, cy, 4, regs, fill=P["nuc"], stroke="none")
    elif kind == "blood":
        for i in range(10):
            cx, cy = x + rnd.uniform(20, w - 20), y + rnd.uniform(20, h - 20)
            d.circle(cx, cy, 15, regs, fill=P["rbc"], stroke=INK, stroke_width=1.5)
            d.circle(cx, cy, 6, regs, fill="#e98a80", stroke="none")
        d.circle(x + w * 0.55, y + h * 0.5, 20, regs, fill="#efe1f1", stroke=INK, stroke_width=1.5)
        d.path(f"M{x+w*0.55-10},{y+h*0.5} c5,-12 15,-6 10,4 c8,-4 12,8 0,10", regs, fill=P["nuc"], stroke="none")
    elif kind == "mesen":
        for i in range(7):
            cx, cy = x + rnd.uniform(20, w - 20), y + rnd.uniform(20, h - 20)
            for k in range(4):
                a = rnd.uniform(0, 2 * math.pi)
                d.line([(cx, cy), (cx + 40 * math.cos(a), cy + 40 * math.sin(a))], regs, stroke="#b58ab5",
                       stroke_width=3, **g)
            d.ellipse(cx, cy, 11, 8, regs, fill="#e3c7e8", stroke=INK, stroke_width=1.2)
            d.circle(cx, cy, 5, regs, fill=P["nuc"], stroke="none")


def ct_grid():
    """Nine connective tissues in a 3 x 3 grid."""
    d = Doc()
    kinds = ["areolar", "adipose", "reticular", "dreg", "dirreg", "fibro", "hyaline", "blood", "mesen"]
    for i, k in enumerate(kinds):
        x, y = 20 + (i % 3) * 230, 20 + (i // 3) * 230
        _tissue_panel(d, k, x, y, 220, 220, [])
    for i, k in enumerate(kinds):
        x, y = 20 + (i % 3) * 230, 20 + (i // 3) * 230
        d.rect(x, y, 220, 220, [k], rx=14, tint=True)
    return d


def areolar():
    """Loose (areolar) connective tissue in a round microscope field: fibres and cells in ground substance,
    a mast cell, fibroblasts, a macrophage."""
    d = Doc()
    cx, cy, R = 360, 360, 255
    d.defs.append(f'<clipPath id="ar"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath>')
    g = dict(clip_path="url(#ar)")
    d.circle(cx, cy, R + 14, None, fill="#efe6e0", stroke=INK, stroke_width=3)
    d.circle(cx, cy, R, ["ecm", "ground"], fill="#fbeef0", stroke=INK, stroke_width=2)
    rnd = random.Random(11)
    for i in range(10):        # collagen
        x0, y0 = rnd.uniform(120, 600), rnd.uniform(120, 600)
        pts = [(x0, y0), (x0 + rnd.uniform(-120, 120), y0 + rnd.uniform(-120, 120)),
               (x0 + rnd.uniform(-200, 200), y0 + rnd.uniform(-200, 200))]
        d.curve(pts, None, stroke="#8c5a5a", stroke_width=13, **g)
        d.curve(pts, ["ecm", "fibers"], stroke="#d58a8a", stroke_width=9, **g)
    for i in range(14):        # elastic
        x0, y0 = rnd.uniform(120, 600), rnd.uniform(120, 600)
        pts = [(x0, y0), (x0 + rnd.uniform(-80, 80), y0 + rnd.uniform(-80, 80)),
               (x0 + rnd.uniform(-160, 160), y0 + rnd.uniform(-160, 160))]
        d.curve(pts, None, stroke="#3b2a3b", stroke_width=6, **g)
        d.curve(pts, ["ecm", "fibers"], stroke="#6e4a6e", stroke_width=2.5, **g)
    for x, y in [(250, 260), (470, 500), (500, 250)]:     # fibroblasts
        d.shape([(x - 50, y + 10), (x - 10, y - 14), (x + 45, y - 22), (x + 20, y + 12)], ["fibroblast"],
                fill="#f0c9d9", stroke=INK, stroke_width=1.8)
        d.ellipse(x, y - 3, 16, 7, ["fibroblast"], fill=P["nuc"], stroke=INK, stroke_width=1)
    d.ellipse(350, 400, 58, 48, ["mast"], fill="#e9d3ef", stroke=INK, stroke_width=2.2)
    rnd = random.Random(5)
    for i in range(40):
        an, r = rnd.uniform(0, 2 * math.pi), rnd.uniform(0, 44)
        d.circle(350 + r * math.cos(an), 400 + r * 0.8 * math.sin(an), 4, ["mast"], fill="#6c3f86", stroke="none")
    d.ellipse(350, 400, 16, 14, ["mast"], fill=P["nuc"], stroke=INK, stroke_width=1)
    d.ellipse(260, 500, 32, 28, ["macrophage"], fill="#f3d9c9", stroke=INK, stroke_width=2)
    d.ellipse(260, 500, 12, 10, ["macrophage"], fill=P["nuc"], stroke="none")
    return d


def cartilage():
    """Hyaline cartilage: chondrocytes sitting in lacunae in a smooth matrix."""
    d = Doc()
    d.rect(20, 20, 680, 680, ["matrix"], fill="#e4eef0", rx=24, stroke=INK, stroke_width=3)
    rnd = random.Random(2)
    pts = [(150, 160), (190, 175), (420, 140), (560, 230), (300, 330), (330, 350), (130, 450), (480, 450),
           (510, 470), (300, 580), (600, 600), (210, 640)]
    for i, (x, y) in enumerate(pts):
        d.ellipse(x, y, 42, 32, ["lacuna"], fill="#fbfdfd", stroke=INK, stroke_width=2.2, rot=rnd.uniform(-30, 30))
    for i, (x, y) in enumerate(pts):
        d.ellipse(x, y, 30, 21, ["chondrocyte"], fill="#c49cc2", stroke=INK, stroke_width=1.6)
        d.circle(x, y, 9, ["chondrocyte"], fill=P["nuc"], stroke="none")
    return d


def blood(wbc=5, kind="normal"):
    """Blood smear: red cells, platelets and white cells in plasma. kind: normal | leukemia."""
    d = Doc()
    d.circle(360, 360, 279, None, fill="#efe6e0", stroke=INK, stroke_width=3)
    d.circle(360, 360, 265, ["plasma"], fill=P["plasma"], stroke=INK, stroke_width=2)
    rnd = random.Random(7)
    occupied = []

    def free(x, y, r):
        return all((x - a) ** 2 + (y - b) ** 2 > (r + c + 4) ** 2 for a, b, c in occupied)
    ring = lambda r, n, a0, kinds: [(360 + r * math.cos(a0 + 2 * math.pi * k / n),
                                     360 + r * math.sin(a0 + 2 * math.pi * k / n), kinds[k % len(kinds)]) for k in range(n)]
    wpos = {"normal": [(250, 250, "neut"), (470, 240, "lymph"), (360, 400, "mono"), (500, 460, "eos"),
                       (230, 480, "baso")],
            "few": [(360, 360, "neut")],
            "many": ring(110, 5, 0.3, ["neut", "lymph", "neut", "mono", "neut"]) +
                    ring(205, 8, 0.1, ["neut", "lymph", "neut", "eos", "neut", "neut", "lymph", "neut"])}[
        kind if kind != "leukemia" else "many"]
    for x, y, t in wpos:
        occupied.append((x, y, 40))
    inside = lambda x, y, r: (x - 360) ** 2 + (y - 360) ** 2 < (262 - r) ** 2
    for i in range(500):
        x, y = rnd.uniform(90, 630), rnd.uniform(90, 630)
        if inside(x, y, 24) and free(x, y, 24):
            occupied.append((x, y, 24))
            d.circle(x, y, 24, ["rbc"], fill=P["rbc"], stroke=INK, stroke_width=1.5)
            d.circle(x, y, 10, ["rbc"], fill="#e98a80", stroke="none")
    for i in range(80):
        x, y = rnd.uniform(90, 630), rnd.uniform(90, 630)
        if inside(x, y, 6) and free(x, y, 6):
            occupied.append((x, y, 6))
            d.shape(blob(x, y, 6, 5, 6, 0.2, i), ["platelet"], fill="#a77bb6", stroke=INK, stroke_width=1)
    for x, y, t in wpos:
        regs = ["wbc", t] + (["gran"] if t in ("neut", "eos", "baso") else ["agran"])
        if kind == "leukemia":
            d.circle(x, y, 36, regs, fill="#e2d3ef", stroke=INK, stroke_width=2)
            d.circle(x, y, 28, regs, fill="#7c4f99", stroke=INK, stroke_width=1.2)
            d.circle(x + 8, y - 6, 5, regs, fill="#b391cc", stroke="none")
            continue
        r = {"lymph": 26, "mono": 40}.get(t, 34)
        cyt = {"eos": "#f6d2c8", "baso": "#e5d5ef", "lymph": "#dfe2f3", "mono": "#ece1ef"}.get(t, "#f1e4ee")
        d.circle(x, y, r, regs, fill=cyt, stroke=INK, stroke_width=2)
        if t == "neut":
            for dx, dy in [(-12, -8), (4, -12), (12, 6), (-4, 10)]:
                d.circle(x + dx, y + dy, 8, regs, fill=P["nuc"], stroke="none")
        elif t == "eos":
            for k in range(18):
                a = rnd.uniform(0, 2 * math.pi)
                d.circle(x + 24 * math.cos(a) * rnd.random(), y + 24 * math.sin(a) * rnd.random(), 3, regs,
                         fill="#e2533f", stroke="none")
            d.circle(x - 9, y, 9, regs, fill=P["nuc"], stroke="none")
            d.circle(x + 9, y, 9, regs, fill=P["nuc"], stroke="none")
        elif t == "baso":
            d.circle(x, y, 14, regs, fill=P["nuc"], stroke="none")
            for k in range(22):
                a = rnd.uniform(0, 2 * math.pi)
                d.circle(x + 26 * math.cos(a) * rnd.random(), y + 26 * math.sin(a) * rnd.random(), 3.5, regs,
                         fill="#3f2a6c", stroke="none")
        elif t == "lymph":
            d.circle(x, y, 21, regs, fill=P["nuc"], stroke="none")
        elif t == "mono":
            d.path(f"M{x-24},{y-10} C{x-10},{y-30} {x+28},{y-20} {x+22},{y+4} C{x+10},{y-6} {x},{y+2} "
                   f"{x+6},{y+20} C{x-14},{y+26} {x-30},{y+8} {x-24},{y-10} Z", regs, fill=P["nuc"], stroke="none")
    return d


# ---------------------------------------------------------------------------------------------------------
def skin():
    """Cross section of skin: epidermis, dermis, hypodermis, hair, sebaceous gland, sweat glands."""
    d = Doc()
    d.rect(0, 0, 720, 720, fill="#fff", stroke="none")
    surf = "M0,120 C80,105 160,135 240,118 C320,102 400,132 480,116 C560,102 640,130 720,115"
    d.path(surf + " L720,430 L0,430 Z", ["cutaneous", "dermis"], fill="#f3c7b7", stroke=INK)
    d.path("M0,430 L720,430 L720,720 L0,720 Z", ["hypodermis"], fill=P["fat"], stroke=INK)
    for i in range(6):
        for j in range(5):
            d.shape(blob(60 + i * 125 + (j % 2) * 60, 470 + j * 55, 50, 24, 8, 0.1, i + j), ["hypodermis"],
                    fill="#fbefbd", stroke="#d8c070", stroke_width=1.5)
    d.path(surf + " L720,205 C640,220 560,192 480,206 C400,222 320,192 240,208 C160,224 80,196 0,210 Z",
           ["cutaneous", "epidermis"], fill="#e9a99b", stroke=INK)
    d.path(surf + " L720,135 C640,150 560,122 480,136 C400,152 320,122 240,138 C160,154 80,126 0,140 Z",
           ["cutaneous", "epidermis", "corneum", "keratin"], fill="#f1dcc8", stroke=INK, stroke_width=1.5)
    # hair + follicle + sebaceous gland with sebum
    d.path("M300,500 C298,380 305,250 312,60", None, stroke="#4b3527", stroke_width=9, fill="none")
    d.path("M286,505 C282,380 290,250 298,150 M330,505 C326,380 330,250 330,150", ["follicle"], stroke=INK,
           stroke_width=2.5)
    d.ellipse(308, 510, 26, 20, ["follicle"], fill="#e0a08c", stroke=INK)
    d.shape([(332, 250), (390, 228), (408, 270), (380, 300), (334, 300)], ["sebaceous"], fill="#f7e9b0",
            stroke=INK)
    for x, y in [(352, 258), (372, 268), (390, 258), (358, 284), (380, 288)]:
        d.circle(x, y, 7, ["sebaceous", "sebum"], fill="#efd36a", stroke="none")
    d.path("M334,252 C326,236 322,215 318,180", ["sebum"], stroke="#e8c84c", stroke_width=7)
    # eccrine sweat gland: coil in deep dermis, duct to a pore
    d.path("M560,118 C556,200 566,300 556,420", ["eccrine"], stroke=INK, stroke_width=6)
    for k in range(5):
        d.ellipse(556 + (k % 2) * 16 - 8, 440 + k * 10, 26, 10, ["eccrine"], fill="#e7c0d3", stroke=INK,
                  stroke_width=2)
    # apocrine gland: larger coil deeper, emptying into the hair follicle
    d.path("M330,330 C370,350 400,400 420,470", ["apocrine"], stroke=INK, stroke_width=7)
    for k in range(5):
        d.ellipse(430 + (k % 2) * 22 - 11, 500 + k * 14, 38, 14, ["apocrine"], fill="#d9a0c8", stroke=INK,
                  stroke_width=2)
    # vessels
    d.path("M0,470 C120,450 240,490 360,470 C480,450 600,490 720,470", None, stroke=P["artery"], stroke_width=8)
    d.path("M0,488 C120,468 240,508 360,488 C480,468 600,508 720,488", None, stroke=P["vein"], stroke_width=8)
    return d


def thin_thick():
    """Left: thin skin (thin epidermis, hairs). Right: thick skin (thick epidermis, thick stratum corneum)."""
    d = Doc()
    for x0, k in ((30, "thin"), (380, "thick")):
        top = 120
        ep = 30 if k == "thin" else 130
        cor = 8 if k == "thin" else 60
        d.rect(x0, top, 310, 480, None, fill="#f3c7b7", rx=10, stroke=INK)
        d.rect(x0, top, 310, ep, None, fill="#e9a99b", rx=10, stroke=INK)
        d.rect(x0, top, 310, cor, None, fill="#f1dcc8", rx=6, stroke=INK, stroke_width=1.5)
        if k == "thin":
            for hx in (110, 230):
                d.path(f"M{x0+hx},{top+260} C{x0+hx-4},{top+150} {x0+hx+6},{top+40} {x0+hx+14},{top-70}", None,
                       stroke="#4b3527", stroke_width=6)
        else:
            for i in range(6):
                xx = x0 + 20 + i * 50
                d.path(f"M{xx},{top+ep} C{xx+10},{top+ep+30} {xx+30},{top+ep+30} {xx+40},{top+ep}", None,
                       stroke=INK, stroke_width=2)
    for x0, k in ((30, "thin"), (380, "thick")):
        d.rect(x0 - 10, 40, 330, 580, [k], rx=14, tint=True)
    return d


def epidermis():
    """Close-up of the epidermis: basale, spinosum (with a Langerhans cell), granulosum (keratohyalin), corneum."""
    d = Doc()
    d.rect(0, 600, 720, 120, fill="#f3c7b7", stroke="none")
    d.path("M0,600 L720,600", None, stroke=INK, stroke_width=3)
    for i in range(14):        # basale
        d.rect(i * 52, 540, 52, 60, ["basale"], fill="#e9a99b", stroke=INK, stroke_width=1.6)
        d.ellipse(i * 52 + 26, 572, 12, 16, ["basale"], fill=P["nuc"], stroke="none")
    for r in range(4):         # spinosum
        for i in range(11):
            x = i * 68 + (r % 2) * 34 - 20
            d.shape(blob(x + 34, 500 - r * 58, 34, 28, 10, 0.08, i + r * 11), ["spinosum"], fill="#efc1b3",
                    stroke=INK, stroke_width=1.5)
            d.circle(x + 34, 500 - r * 58, 10, ["spinosum"], fill=P["nuc"], stroke="none")
    # Langerhans (dendritic) cell among the spinosum cells
    d.circle(360, 386, 22, ["langerhans"], fill="#c9b2e8", stroke=INK, stroke_width=2)
    for a in range(6):
        ang = 2 * math.pi * a / 6 + 0.3
        d.line([(360 + 20 * math.cos(ang), 386 + 20 * math.sin(ang)),
                (360 + 62 * math.cos(ang), 386 + 52 * math.sin(ang))], ["langerhans"], stroke="#8f6fc0",
               stroke_width=7)
    d.circle(360, 386, 9, ["langerhans"], fill=P["nuc"], stroke="none")
    rnd = random.Random(4)
    for r in range(2):         # granulosum with keratohyalin granules
        for i in range(10):
            x = i * 76 + (r % 2) * 38 - 30
            y = 240 - r * 34
            d.ellipse(x + 38, y, 38, 15, ["granulosum"], fill="#f2d7c8", stroke=INK, stroke_width=1.5)
            d.ellipse(x + 38, y, 9, 5, ["granulosum"], fill=P["nuc"], stroke="none")
            for k in range(7):
                d.circle(x + 38 + rnd.uniform(-28, 28), y + rnd.uniform(-8, 8), 3, ["granulosum", "keratohyalin"],
                         fill="#3b2a3e", stroke="none")
    for r in range(6):         # corneum
        for i in range(8):
            x = i * 95 + (r % 2) * 47 - 40
            d.rect(x, 40 + r * 22, 92, 18, ["corneum"], fill="#f5e6d6", stroke=INK, stroke_width=1.2, rx=8)
    return d


def nail():
    """Fingertip in long section: nail plate, nail bed under it, matrix at the root, cuticle, bone."""
    d = Doc()
    d.shape([(40, 330), (420, 300), (560, 300), (650, 340), (690, 420), (650, 500), (520, 540), (40, 560)],
            fill=P["skin"], stroke=INK, stroke_width=3)
    d.shape([(120, 400), (420, 390), (520, 400), (540, 430), (500, 460), (120, 470)], fill=P["bone"], stroke=INK)
    d.path("M290,318 L600,318 C640,320 660,330 670,350 L640,350 L300,345 Z", ["bed"], fill="#e88f8a", stroke=INK)
    d.path("M230,330 C250,318 270,316 300,318 L300,350 C270,352 250,352 236,356 Z", ["matrix"], fill="#d86f78",
           stroke=INK)
    d.path("M300,300 L610,296 C650,298 678,318 690,350 L672,352 C660,330 640,320 600,318 L300,318 Z", ["plate"],
           fill="#f7ede3", stroke=INK)
    d.path("M240,300 C260,292 285,292 305,298 L300,304 C285,300 262,302 246,308 Z", ["cuticle"], fill="#e6b9a3",
           stroke=INK, stroke_width=1.5)
    return d


def ear_canal():
    """External ear canal in section: wall with ceruminous glands and wax, eardrum at the end."""
    d = Doc()
    d.rect(0, 0, 720, 720, fill=P["skin"], stroke="none")
    d.shape([(0, 250), (200, 270), (420, 300), (600, 320), (640, 340), (640, 400), (600, 420), (420, 440),
             (200, 470), (0, 490)], fill="#fffdf8", stroke=INK, stroke_width=3, smooth=False)
    d.path("M640,330 C655,360 655,390 640,410", None, stroke=INK, stroke_width=6)
    rnd = random.Random(8)
    for x in range(60, 560, 60):
        for top in (True, False):
            y0 = (255 + (x / 600) * 60) if top else (485 - (x / 600) * 60)
            yy = y0 - 60 if top else y0 + 60
            d.path(f"M{x},{y0} L{x+4},{yy}", ["ceruminous"], stroke=INK, stroke_width=3)
            d.ellipse(x + 4, yy + (-14 if top else 14), 18, 14, ["ceruminous"], fill="#e8b46a", stroke=INK,
                      stroke_width=1.8)
    for x, y in [(220, 300), (330, 445), (470, 318)]:
        d.shape(blob(x, y, 22, 12, 8, 0.2, x), ["wax"], fill="#d29a3a", stroke=INK, stroke_width=1.5)
    return d


# ---------------------------------------------------------------------------------------------------------
def flat_bone():
    """Flat skull bone in section: compact bone tables with spongy diploe between."""
    d = Doc()
    d.path("M30,250 C250,170 470,170 690,250 L690,310 C470,230 250,230 30,310 Z", ["outer"], fill=P["bone"],
           stroke=INK, stroke_width=3)
    d.path("M30,310 C250,230 470,230 690,310 L690,420 C470,340 250,340 30,420 Z", ["diploe"], fill=P["spongy"],
           stroke=INK, stroke_width=2)
    rnd = random.Random(6)
    for i in range(70):
        x = rnd.uniform(50, 670)
        t = (x - 30) / 660
        top = 310 - 160 * t * (1 - t) * 1.0
        y = rnd.uniform(top + 10, top + 100)
        d.shape(blob(x, y, rnd.uniform(8, 16), rnd.uniform(6, 11), 7, 0.25, i), ["diploe"], fill="#c8553f",
                stroke="#8f6c52", stroke_width=1.2)
    d.path("M30,420 C250,340 470,340 690,420 L690,480 C470,400 250,400 30,480 Z", ["inner"], fill=P["bone"],
           stroke=INK, stroke_width=3)
    d.path("M30,180 C250,100 470,100 690,180 L690,250 C470,170 250,170 30,250 Z", None, fill=P["skin"], stroke=INK)
    d.path("M30,480 C250,400 470,400 690,480 L690,540 C470,460 250,460 30,540 Z", None, fill="#e9d8de",
           stroke=INK)
    return d


def bone_matrix():
    """Bone matrix close-up: collagen fibres with mineral (hydroxyapatite) crystals on them, an osteocyte."""
    d = Doc()
    d.rect(20, 20, 680, 680, None, fill="#f3ecd9", rx=20, stroke=INK, stroke_width=3)
    rnd = random.Random(9)
    for i in range(9):
        y = 70 + i * 72
        d.curve([(20, y), (240, y + 10), (480, y - 10), (700, y + 6)], ["collagen"], stroke="#d99c8e",
                stroke_width=20)
        for k in range(14):
            x = 40 + k * 48 + rnd.uniform(-8, 8)
            d.rect(x, y - 6 + rnd.uniform(-3, 3), 26, 9, ["crystal"], fill="#f8f8ff", stroke="#7d7d90",
                   stroke_width=1.2)
    d.ellipse(380, 395, 46, 26, ["osteocyte"], fill="#e2c3a6", stroke=INK, stroke_width=2)
    d.ellipse(380, 395, 14, 10, ["osteocyte"], fill=P["nuc"], stroke="none")
    return d


def resorption():
    """An osteoclast sitting in the pit it has dissolved in the bone surface."""
    d = Doc()
    d.rect(0, 0, 720, 720, fill="#fbf3f4", stroke="none")
    d.path("M0,420 L170,420 C210,420 230,500 360,505 C490,500 510,420 550,420 L720,420 L720,720 L0,720 Z", None,
           fill=P["bone"], stroke=INK, stroke_width=3)
    d.path("M180,425 C215,440 235,500 360,505 C485,500 505,440 540,425", ["pit"], stroke=INK, stroke_width=3)
    d.path("M185,425 C220,445 240,498 360,500 C480,498 500,445 535,425 C470,300 250,300 185,425 Z",
           ["osteoclast"], fill="#e3b9d6", stroke=INK, stroke_width=2.5)
    for x, y in [(290, 360), (340, 345), (390, 350), (440, 365), (360, 395)]:
        d.ellipse(x, y, 16, 12, ["osteoclast"], fill=P["nuc"], stroke=INK, stroke_width=1)
    for i in range(16):
        x = 220 + i * 18
        d.path(f"M{x},{460 + abs(i - 8) * -3} l0,14", ["osteoclast"], stroke="#b07aa5", stroke_width=3)
    for x, y in [(80, 480), (640, 470), (110, 600), (620, 620)]:
        d.ellipse(x, y, 30, 16, None, fill="#e2c3a6", stroke=INK, stroke_width=1.6)
    return d


def skull_sinuses():
    """Skull from the front with the paranasal sinuses (frontal, ethmoid, maxillary) shown inside."""
    d = Doc()
    d.shape([(360, 60), (500, 90), (575, 200), (580, 330), (545, 430), (500, 520), (470, 640), (360, 680),
             (250, 640), (220, 520), (175, 430), (140, 330), (145, 200), (220, 90)], fill=P["bone"], stroke=INK,
            stroke_width=3)
    for s in (-1, 1):
        d.shape([(360 + s * 35, 290), (360 + s * 140, 280), (360 + s * 160, 330), (360 + s * 135, 385),
                 (360 + s * 40, 380)], None, fill="#4c4038", stroke=INK)
        d.shape([(360 + s * 40, 410), (360 + s * 130, 410), (360 + s * 140, 500), (360 + s * 50, 520)], ["sinus"],
                fill="#f5f0e6", stroke=INK)
        d.shape([(360 + s * 25, 180), (360 + s * 95, 165), (360 + s * 85, 240), (360 + s * 20, 250)], ["sinus"],
                fill="#f5f0e6", stroke=INK)
        d.rect(360 + (6 if s > 0 else -32), 300, 26, 90, ["sinus"], fill="#f5f0e6", stroke=INK, stroke_width=2)
    d.shape([(360, 395), (395, 490), (360, 510), (325, 490)], None, fill="#4c4038", stroke=INK)
    d.path("M240,560 C300,590 420,590 480,560", None, stroke=INK, stroke_width=3)
    for i in range(8):
        x = 262 + i * 28
        d.rect(x, 560 + abs(i - 3.5) * -2, 24, 34, None, fill="#fbfaf3", stroke=INK, stroke_width=1.6, rx=4)
    return d


def fontanelles():
    """Newborn skull from above: plates of bone with soft membranous gaps (anterior and posterior fontanelles)."""
    d = Doc()
    d.ellipse(360, 370, 230, 300, None, fill=P["bone"], stroke=INK, stroke_width=3)
    d.path("M360,70 L360,670", None, stroke=INK, stroke_width=3)
    d.path("M140,300 C250,260 470,260 580,300", None, stroke=INK, stroke_width=3)
    d.path("M170,560 C260,540 300,560 360,600 C420,560 460,540 550,560", None, stroke=INK, stroke_width=3)
    d.shape([(360, 200), (430, 282), (360, 370), (290, 282)], ["font"], fill="#f2d9cf", stroke=INK, smooth=False)
    d.shape([(360, 560), (400, 605), (320, 605)], ["font"], fill="#f2d9cf", stroke=INK, smooth=False)
    return d


# ---------------------------------------------------------------------------------------------------------
def joint(variant="normal"):
    """A synovial joint, schematic long section.
    variants: normal | oa (worn cartilage, spurs) | ra (thick inflamed synovium) | bursitis | sprain | dislocation"""
    d = Doc()
    dx, dy = (115, 25) if variant == "dislocation" else (0, 0)
    # tendon and bursa on the right, behind
    d.path("M600,0 C612,200 612,470 585,720", ["tendon"], stroke="#e7d9c3", stroke_width=44)
    d.path("M600,0 C612,200 612,470 585,720", None, stroke="#cdbb9f", stroke_width=2)
    br = 1.6 if variant == "bursitis" else 1.0
    d.ellipse(560, 420, 22 * br, 40 * br, ["bursa"] + (["bursitis"] if variant == "bursitis" else []),
              fill="#f0b9ab" if variant == "bursitis" else P["fluid"], stroke=INK, stroke_width=2)
    # capsule: fibrous layer, synovial membrane, cavity full of synovial fluid
    d.rect(190, 215, 340, 300, ["capsule"], fill="#efdcc9", rx=70, stroke=INK, stroke_width=3)
    sw = 26 if variant == "ra" else 9
    d.rect(200, 225, 320, 280, ["synovium"] + (["ra"] if variant == "ra" else []),
           fill="#e47d78" if variant == "ra" else "#eaa99e", rx=62, stroke=INK, stroke_width=1.5)
    d.rect(200 + sw, 225 + sw, 320 - 2 * sw, 280 - 2 * sw, ["fluid", "cavity"], fill=P["fluid"],
           rx=max(10, 62 - sw), stroke="none")
    if variant == "ra":
        for x, y in [(240, 270), (480, 262), (238, 460), (482, 468), (300, 245), (420, 486)]:
            d.shape(blob(x, y, 30, 22, 9, 0.3, x + y), ["ra"], fill="#e47d78", stroke=INK, stroke_width=1.5)
    # upper bone
    d.path("M290,0 L430,0 L430,150 C430,200 490,215 492,268 C494,320 440,338 360,338 C280,338 226,320 228,268 "
           "C230,215 290,200 290,150 Z", ["upper"], fill=P["bone"], stroke=INK, stroke_width=3)
    if variant == "oa":
        d.path("M236,288 C255,322 300,334 330,336", ["cartilage"], stroke="#bfe0e6", stroke_width=10)
        d.path("M330,336 C370,338 420,334 470,312", ["oa"], stroke="#d9b48c", stroke_width=6)
        d.path("M226,250 L204,262 L230,280 Z", ["oa"], fill=P["bone2"], stroke=INK, stroke_width=2)
        d.path("M494,250 L518,258 L492,282 Z", ["oa"], fill=P["bone2"], stroke=INK, stroke_width=2)
    else:
        d.path("M234,282 C250,322 300,336 360,336 C420,336 470,322 486,282", ["cartilage"], stroke="#bfe0e6",
               stroke_width=14)
    # lower bone
    lb = (f"M{290+dx},720 L{290+dx},560 C{290+dx},520 {228+dx},505 {228+dx},440 C{228+dx},400 {260+dx},{382+dy} "
          f"{360+dx},{382+dy} C{460+dx},{382+dy} {492+dx},400 {492+dx},440 C{492+dx},505 {430+dx},520 {430+dx},560 "
          f"L{430+dx},720 Z")
    d.path(lb, ["lower"] + (["dislocation"] if variant == "dislocation" else []), fill=P["bone"], stroke=INK,
           stroke_width=3)
    if variant == "oa":
        d.path(f"M240,404 C270,390 300,386 330,385", ["cartilage"], stroke="#bfe0e6", stroke_width=8)
        d.path(f"M330,385 C380,384 430,390 478,404", ["oa"], stroke="#d9b48c", stroke_width=6)
    else:
        d.path(f"M{238+dx},{406+dy} C{270+dx},{390+dy} {320+dx},{385+dy} {360+dx},{385+dy} "
               f"C{400+dx},{385+dy} {450+dx},{390+dy} {482+dx},{406+dy}", ["cartilage"], stroke="#bfe0e6",
               stroke_width=14)
    # collateral ligament outside the capsule on the left
    if variant == "sprain":
        d.path("M176,200 L178,318", ["ligament", "sprain"], stroke="#ead9c2", stroke_width=26)
        d.path("M180,378 L182,520", ["ligament", "sprain"], stroke="#ead9c2", stroke_width=26)
        d.path("M164,318 L192,326 L166,338 L194,348 L166,358 L192,378", ["sprain"], stroke=INK, stroke_width=3)
    else:
        d.path(f"M176,200 L{180 + dx * 0.5},520", ["ligament"], stroke="#ead9c2", stroke_width=26)
        d.path(f"M176,200 L{180 + dx * 0.5},520", None, stroke="#cdbb9f", stroke_width=1.5)
    return d


def knee_triad():
    """Right knee from the front, schematic: lateral (fibula side) on the picture's left.
    ACL, MCL and medial meniscus are the 'unhappy triad'."""
    d = Doc()
    # tibia + fibula
    d.path("M300,720 L300,520 C300,470 222,450 220,400 L222,372 L498,372 L500,400 C498,450 420,470 420,520 "
           "L420,720 Z", None, fill=P["bone"], stroke=INK, stroke_width=3)
    d.path("M200,430 C180,440 176,470 190,490 L196,720 L236,720 L232,490 C246,470 240,440 222,432 Z", None,
           fill=P["bone"], stroke=INK, stroke_width=3)
    # menisci on the plateau
    d.path("M226,370 C240,352 300,346 342,352 L340,366 C300,362 254,366 232,380 Z", None, fill="#d9e6e8",
           stroke=INK, stroke_width=2)
    d.path("M494,370 C480,352 420,346 378,352 L380,366 C420,362 466,366 488,380 Z", ["medial_meniscus", "triad"],
           fill="#d9e6e8", stroke=INK, stroke_width=2)
    # PCL behind, ACL in front
    d.path("M352,372 L392,270", None, stroke="#d6bda4", stroke_width=16)
    # femur
    d.path("M300,0 L420,0 L420,170 C440,220 500,240 500,300 C500,340 470,350 440,348 C410,346 392,330 380,300 "
           "L340,300 C328,330 310,346 280,348 C250,350 220,340 220,300 C220,240 280,220 300,170 Z", None,
           fill=P["bone"], stroke=INK, stroke_width=3)
    d.path("M372,372 L328,282", ["acl", "triad"], stroke="#e2c9b0", stroke_width=20)
    d.path("M372,372 L328,282", None, stroke="#b9a084", stroke_width=1.5)
    # collateral ligaments
    d.path("M500,250 C516,320 512,420 496,520", ["mcl", "triad"], stroke="#e2c9b0", stroke_width=26)
    d.path("M220,260 C200,320 196,400 204,470", None, stroke="#e2c9b0", stroke_width=18)
    return d


def sarcomere():
    """One sarcomere and a bit of its neighbours: Z discs, thin (actin) and thick (myosin) filaments."""
    d = Doc()
    d.rect(0, 160, 720, 400, None, fill="#fbeef0", stroke="none")
    # I band shading (both halves in the shown sarcomere)
    d.rect(120, 175, 110, 360, ["iband", "sarcomere"], fill="#fdfaf5", stroke="none")
    d.rect(490, 175, 110, 360, ["iband", "sarcomere"], fill="#fdfaf5", stroke="none")
    d.rect(230, 175, 260, 360, ["sarcomere", "aband"], fill="#f2dbe0", stroke="none")
    for y in range(200, 530, 40):
        for z0, z1 in [(120, 320), (400, 600), (-180, 20), (700, 900)]:
            d.path(f"M{z0},{y} L{z1},{y}", None, stroke="#c9727a", stroke_width=4)
    for y in range(220, 520, 40):
        for c in (360,):
            d.path(f"M{c-130},{y} L{c+130},{y}", None, stroke="#6a4d7e", stroke_width=10)
            for k in range(-120, 130, 20):
                if abs(k) > 20:
                    d.path(f"M{c+k},{y-7} l{6 if k > 0 else -6},-6 M{c+k},{y+7} l{6 if k > 0 else -6},6", None,
                           stroke="#6a4d7e", stroke_width=2.5)
    d.path("M120,170 L120,540 M600,170 L600,540", None, stroke=INK, stroke_width=5)
    d.path("M360,180 L360,530", None, stroke="#6a4d7e", stroke_width=3)
    return d
