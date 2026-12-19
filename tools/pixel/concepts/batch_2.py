"""Reading pictures for batch 2 (Units 1-4): labeled figure panels and idea pictures. v1.0.0.

Figure panels come from the same label-free OpenStax figures as the cards (clean.py), pixelated
with pixelize.py; label spots are read from the figure's own leader lines (fig px, noted at each
spot) or, where the figure draws the structure without a leader, from the structure itself
(noted "drawn"). Idea pictures (reaction shapes, pH scale, flow and tree diagrams) are drawn on
the pixel grid; their facts follow OpenStax A&P 2e and the reading text.
"""
import os
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
from build_concept import canvas, box, arrow, credit, icon, FONT, BIG, INK, GREY, FILL, EDGE, _wrap_all  # noqa
import pixelize as px  # noqa: E402
from clean import clean_figure  # noqa: E402

F = 3
OS = "Adapted from OpenStax Anatomy and Physiology 2e, fig {}, CC BY 4.0"


# ---------- helpers ----------------------------------------------------------------------------

def fig_art(fig, crop, k, people=False, merge=10):
    """Label-free figure crop pixelated; art px per fig px is k / 3. Returns (art, to_art)."""
    clean = clean_figure(fig, crop)
    h, w = clean.shape[:2]
    big = Image.fromarray(clean).resize((round(w * k), round(h * k)), Image.LANCZOS)
    small, _ = px.pixelize(big, F, 1, leaders=False, merge=merge, flat_skin=people)
    art = Image.fromarray(px.to_rgb(small))
    s = art.width / w
    return art, (lambda x, y: (int(round((x - crop[0]) * s)), int(round((y - crop[1]) * s))))


def text(d, x, y, t, colour=INK, font=FONT):
    d.text((x, y - 3), t.upper(), font=font, fill=colour)


def tag(d, t, x, y, spot, side, width=80):
    """Label text at (x, y) (y = top of the caps) with a 1-px leader to spot and a 2x2 dot.
    side 'L': text ends at x (leader leaves its right end); 'R': text starts at x."""
    lines = _wrap_all(t, width)
    for i, l in enumerate(lines):
        tw = FONT.getlength(l)
        text(d, x - tw if side == "L" else x, y + 7 * i, l)
    ly = y + 2
    lx = x + 2 if side == "L" else x - 3
    d.line((lx, ly, spot[0], spot[1]), fill=INK, width=1)
    d.rectangle((spot[0] - 1, spot[1] - 1, spot[0], spot[1]), fill=INK)
    return 7 * len(lines)


def paste(im, art, x, y):
    im.paste(art, (x, y))
    return lambda p: (p[0] + x, p[1] + y)


def centred(d, cx, y, t, colour=INK, font=FONT):
    d.text((cx - font.getlength(t.upper()) // 2, y - 3 if font is FONT else y - 7), t.upper(), font=font, fill=colour)


# ---------- ch1-ser-p1: fist in a balloon beside the heart in its pericardium (fig 1.17) -------

def ser_balloon():
    k = 1.5
    heart, h2a = fig_art("1.17", (0, 0, 300, 389), k)
    ball, b2a = fig_art("1.17", (440, 0, 784, 389), k, people=True)
    gap = 116
    W = heart.width + gap + ball.width + 8
    H = max(heart.height, ball.height) + 16
    im, d = canvas(W, H)
    hp = paste(im, heart, 4, 12)
    bp = paste(im, ball, 4 + heart.width + gap, 12)
    centred(d, 4 + heart.width // 2, 4, "heart in its pericardium", GREY)
    centred(d, 4 + heart.width + gap + ball.width // 2, 4, "fist in a balloon", GREY)
    xl = 4 + heart.width + 20                     # heart labels, leaders run left
    # spots from fig 1.17's own leader ends
    tag(d, "visceral layer", xl, 60, hp(h2a(228, 152)), "R")
    tag(d, "fluid space", xl, 84, hp(h2a(258, 182)), "R")
    tag(d, "parietal layer", xl, 108, hp(h2a(269, 207)), "R")
    xr = 4 + heart.width + gap - 8                # balloon labels, leaders run right
    tag(d, "air space", xr, 140, bp(b2a(467, 258)), "L")
    tag(d, "balloon", xr, 168, bp(b2a(479, 312)), "L")
    return credit(im, d, OS.format("1.17"))



# ---------- ch2-atom-p1: a carbon atom, two shells (model as in fig 2.7b) -----------------------

def ball(d, cx, cy, r, fam, sign=None):
    dark, mid, light = (px.HEX(c) for c in px.FAMILIES[fam])
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=mid, outline=INK)
    if sign:
        d.line((cx - 1, cy, cx + 1, cy), fill=px.BG)
        if sign == "+":
            d.line((cx, cy - 1, cx, cy + 1), fill=px.BG)


def ring(d, cx, cy, r, colour=GREY):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=colour)


def atom():
    W, H = 330, 176
    im, d = canvas(W, H)
    cx, cy, r1, r2 = 96, 90, 40, 72
    ring(d, cx, cy, r1)
    ring(d, cx, cy, r2)
    # nucleus of carbon-12: 6 protons (+) and 6 neutrons, packed
    pts = [(0, 0), (8, 0), (-8, 0), (4, 7), (-4, 7), (4, -7), (-4, -7), (12, 7), (-12, -7), (0, 14), (0, -14), (12, -7)]
    kinds = ["p", "n", "n", "p", "n", "n", "p", "p", "n", "p", "n", "p"]
    order = sorted(range(12), key=lambda i: pts[i][1])
    for i in order:
        x, y = pts[i]
        if kinds[i] == "p":
            ball(d, cx + x, cy + y, 4, "red", "+")
        else:
            ball(d, cx + x, cy + y, 4, "yellow")
    # 2 electrons in the first shell, 4 in the valence shell (fig 2.7b places them like this)
    import math
    for a in (90, 270):
        ball(d, cx + round(r1 * math.cos(math.radians(a))), cy - round(r1 * math.sin(math.radians(a))), 5, "blue", "-")
    for a in (45, 135, 225, 315):
        ball(d, cx + round(r2 * math.cos(math.radians(a))), cy - round(r2 * math.sin(math.radians(a))), 5, "blue", "-")
    xl = 196
    tag(d, "proton (+)", xl, 64, (cx + 13, cy - 8), "R")
    tag(d, "neutron (no charge)", xl, 80, (cx + 9, cy + 1), "R", width=130)
    tag(d, "electron (-)", xl, 30, (cx + round(r2 * 0.707) + 3, cy - round(r2 * 0.707)), "R")
    tag(d, "electron shell (first)", xl, 104, (cx + r1, cy + 4), "R", width=130)
    tag(d, "valence shell (outer)", xl, 132, (cx + r2, cy + 10), "R", width=130)
    centred(d, cx, 4, "carbon atom", GREY)
    d.text((xl, 6 - 3), "6 PROTONS, 6 NEUTRONS", font=FONT, fill=GREY)
    d.text((xl, 14 - 3), "6 ELECTRONS: 2 + 4", font=FONT, fill=GREY)
    return credit(im, d, "Based on OpenStax Anatomy and Physiology 2e, figs 2.3 and 2.7 (atom models), CC BY 4.0")


# ---------- ch2-bond-p1: water molecules and a hydrogen bond (layout of fig 2.11) ---------------

def dashed(d, a, b, on=2, off=2, width=1):
    import math
    L = math.hypot(b[0] - a[0], b[1] - a[1])
    n = int(L // (on + off)) + 1
    for i in range(n):
        t0, t1 = i * (on + off) / L, min(1, (i * (on + off) + on) / L)
        p0 = (a[0] + (b[0] - a[0]) * t0, a[1] + (b[1] - a[1]) * t0)
        p1 = (a[0] + (b[0] - a[0]) * t1, a[1] + (b[1] - a[1]) * t1)
        d.line((p0, p1), fill=INK, width=width)


def water():
    s, ox, oy = 0.5, 92, 14
    P = lambda x, y: (int(ox + x * s), int(oy + y * s))
    mols = [((116, 60), (42, 133), (190, 133)), ((415, 60), (342, 133), (490, 133)), ((265, 210), (190, 287), (340, 287))]
    W, H = 92 + 266 + 96, 14 + 160 + 8
    im, d = canvas(W, H)
    # bonds first, atoms on top (fig 2.11: solid covalent bonds, dashed hydrogen bonds)
    for o, h1, h2 in mols:
        for h in (h1, h2):
            d.line((P(*o), P(*h)), fill=INK, width=2)
    for a, b in (((190, 133), (265, 210)), ((342, 133), (265, 210))):
        dashed(d, P(*a), P(*b), 2, 2, 2)
    for o, h1, h2 in mols:
        for h in (h1, h2):
            x, y = P(*h)
            d.ellipse((x - 11, y - 11, x + 11, y + 11), fill=px.HEX("#efe9dc"), outline=INK)
            d.text((x - 2, y - 5), "H", font=FONT, fill=INK)
        x, y = P(*o)
        d.ellipse((x - 20, y - 20, x + 20, y + 20), fill=px.HEX("#ef6a62"), outline=INK)
        d.text((x - 2, y - 5), "O", font=FONT, fill=INK)
    # spots: the hydrogen bond from fig 2.11's own leader; bonds and atoms as drawn
    tag(d, "covalent bond", 84, 60, P(79, 96), "L", width=80)
    tag(d, "hydrogen bond", 84, 96, P(214, 166), "L", width=80)
    tag(d, "oxygen: slightly negative", 84, 30, P(84, 46), "L", width=80)
    tag(d, "hydrogen: slightly positive", W - 92, 92, P(505, 133), "R", width=88)
    return credit(im, d, "Based on OpenStax Anatomy and Physiology 2e, figs 2.10 and 2.11 (water molecules), CC BY 4.0")


# ---------- ch2-rxn-p1: synthesis, decomposition, exchange (OpenStax 2.3, reading text) --------

RX = {"A": "red", "B": "blue", "C": "green", "D": "yellow"}


def piece(d, x, cy, name):
    """One reactant letter as a ball; returns the x after it."""
    fam = RX[name]
    dark, mid, light = (px.HEX(c) for c in px.FAMILIES[fam])
    d.ellipse((x, cy - 8, x + 16, cy + 8), fill=light, outline=INK)
    d.text((x + 6, cy - 5), name, font=FONT, fill=INK)
    return x + 16


def mol(d, x, cy, names):
    """Bonded letters: balls joined by a short bond bar."""
    for i, n in enumerate(names):
        if i:
            d.line((x, cy, x + 4, cy), fill=INK, width=2)
            x += 4
        x = piece(d, x, cy, n)
    return x


def plus(d, x, cy):
    d.text((x + 3, cy - 5), "+", font=FONT, fill=INK)
    return x + 12


def yields(d, x, cy):
    arrow(d, [(x + 3, cy), (x + 21, cy)])
    return x + 26


def reactions():
    W, H = 316, 120
    im, d = canvas(W, H)
    rows = [("synthesis", [["A"], "+", ["B"], ">", ["A", "B"]], "small pieces join"),
            ("decomposition", [["A", "B"], ">", ["A"], "+", ["B"]], "one splits in two"),
            ("exchange", [["A", "B"], "+", ["C", "D"], ">", ["A", "D"], "+", ["B", "C"]], "partners swap")]
    for i, (name, seq, note) in enumerate(rows):
        y = 8 + i * 38
        text(d, 4, y, name, EDGE["purple"])
        text(d, 4, y + 9, note, GREY)
        x, cy = 104, y + 6
        for t in seq:
            x = plus(d, x, cy) if t == "+" else yields(d, x, cy) if t == ">" else mol(d, x, cy, t) + 2
    return credit(im, d, "Based on OpenStax Anatomy and Physiology 2e, section 2.3 (types of chemical reactions)")


# ---------- ch2-inorg-p1: the pH scale, with the examples of fig 2.17 ---------------------------

def ph_scale():
    W, H = 340, 146
    im, d = canvas(W, H)
    x0, u, yb = 25, 20, 72                     # pH 0 at x0, 20 art px per pH unit, bar top
    X = lambda p: int(x0 + p * u)
    Y, Pp = px.FAMILIES["yellow"], px.FAMILIES["purple"]
    bands = [(0, 2.5, Y[0]), (2.5, 5, Y[1]), (5, 6.5, Y[2]), (6.5, 7.5, "#fbf7ef"),
             (7.5, 9, Pp[2]), (9, 11.5, Pp[1]), (11.5, 14, Pp[0])]
    for a, b, c in bands:
        d.rectangle((X(a), yb, X(b), yb + 12), fill=px.HEX(c))
    d.rectangle((X(0), yb, X(14), yb + 12), outline=INK)
    for p in range(15):
        d.line((X(p), yb + 12, X(p), yb + 15), fill=INK)
        t = str(p)
        d.text((X(p) - FONT.getlength(t) // 2, yb + 18 - 3), t, font=FONT, fill=INK)
    d.line((X(7), yb - 6, X(7), yb + 15), fill=INK)
    centred(d, X(7), yb - 16, "neutral", INK)
    text(d, X(0), yb + 30, "< more acidic", EDGE["cream"])
    t = "more basic >"
    text(d, X(14) - int(FONT.getlength(t.upper())), yb + 30, t, EDGE["purple"])

    def ex(p, t, y, side, col=INK, below=False):
        tw = int(FONT.getlength(t.upper()))
        tx = X(p) + 3 if side == "R" else X(p) - 3 - tw
        d.text((tx, y - 3), t.upper(), font=FONT, fill=col)
        if below:
            d.line((X(p), yb + 13, X(p), y + 2), fill=col)
        else:
            d.line((X(p), y, X(p), yb - 1), fill=col)
    # examples and values as in fig 2.17; body fluids in red, below the bar
    ex(2, "lemon juice, vinegar", 6, "R")
    ex(13.5, "bleach", 6, "L")
    ex(5, "black coffee", 22, "R")
    ex(9.5, "baking soda", 22, "R")
    ex(6.45, "urine, saliva 6.3-6.6", yb + 44, "L", EDGE["red"], True)
    ex(7.4, "blood 7.4", yb + 44, "R", EDGE["red"], True)
    d.text((4, yb + 58 - 3), "EACH STEP IS A TENFOLD CHANGE IN H+", font=FONT, fill=GREY)
    return credit(im, d, "Based on OpenStax Anatomy and Physiology 2e, fig 2.17 (the pH scale), CC BY 4.0")


# ---------- ch2-org-p1: three lipids side by side (shapes as in figs 2.21, 2.23 and 3.2) ------

def tail(d, pts, w=4):
    """A fatty acid tail: a cream band (1-px outline) with a zigzag carbon chain along pts."""
    import math
    cream = px.HEX(px.FAMILIES["cream"][2])

    def band(a, b, hw, ea, eb):
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
        nx, ny = -uy, ux
        a2 = (a[0] - ux * ea, a[1] - uy * ea)
        b2 = (b[0] + ux * eb, b[1] + uy * eb)
        return [(a2[0] + nx * hw, a2[1] + ny * hw), (b2[0] + nx * hw, b2[1] + ny * hw),
                (b2[0] - nx * hw, b2[1] - ny * hw), (a2[0] - nx * hw, a2[1] - ny * hw)]
    segs = list(zip(pts, pts[1:]))
    n = len(segs)
    for i, (a, b) in enumerate(segs):            # outline: joints overlap, a cap at the free end
        d.polygon(band(a, b, w + 1, 0, 1 if i == n - 1 else 0), fill=INK)
    for j in pts[1:-1]:
        d.ellipse((j[0] - w - 1, j[1] - w - 1, j[0] + w + 1, j[1] + w + 1), fill=INK)
    for i, (a, b) in enumerate(segs):
        d.polygon(band(a, b, w, 0, 0), fill=cream)
    for j in pts[1:-1]:
        d.ellipse((j[0] - w, j[1] - w, j[0] + w, j[1] + w), fill=cream)
    for a, b in segs:
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
        nx, ny = -uy, ux
        zz = [(a[0] + ux * t + nx * (2 if i % 2 else -2), a[1] + uy * t + ny * (2 if i % 2 else -2))
              for i, t in enumerate(range(2, int(L) - 1, 4))]
        if len(zz) > 1:
            d.line(zz, fill=EDGE["cream"], width=1)


def hexagon(cx, cy, r):
    import math
    return [(cx + r * math.cos(math.radians(30 + 60 * k)), cy + r * math.sin(math.radians(30 + 60 * k))) for k in range(6)]


def steroid_rings(d, x, y, r=11):
    import math
    fill = px.HEX(px.FAMILIES["cream"][2])
    h = math.sqrt(3) * r
    A, B = (x, y), (x + h, y)
    C = (B[0] + h / 2, B[1] - 1.5 * r)
    for c in (A, B, C):
        d.polygon(hexagon(*c, r), fill=fill, outline=INK)
    # ring D: a 5-membered ring on ring C's right edge
    p1, p2 = (C[0] + h / 2, C[1] - r / 2), (C[0] + h / 2, C[1] + r / 2)
    a = r / (2 * math.tan(math.radians(36)))
    R = r / (2 * math.sin(math.radians(36)))
    cx, cy = p1[0] + a, (p1[1] + p2[1]) / 2
    pent = [(cx + R * math.cos(math.radians(180 + 36 + 72 * k)), cy + R * math.sin(math.radians(180 + 36 + 72 * k))) for k in range(5)]
    d.polygon(pent, fill=fill, outline=INK)
    return A, B, C, (cx, cy)


def lipids():
    W, H = 360, 150
    im, d = canvas(W, H)
    # triglyceride: glycerol backbone + three fatty acids, the bottom one unsaturated (kinked)
    gx, gy = 10, 30
    d.rectangle((gx, gy, gx + 14, gy + 60), fill=px.HEX(px.FAMILIES["rim"][2]), outline=INK)
    for i, ty in enumerate((gy + 10, gy + 30, gy + 50)):
        pts = [(gx + 15, ty), (gx + 90, ty)] if i < 2 else [(gx + 15, ty), (gx + 52, ty), (gx + 86, ty + 18)]
        tail(d, pts)
    centred(d, 55, 8, "triglyceride", EDGE["purple"])
    text(d, 4, 104, "glycerol +", INK)
    text(d, 4, 113, "3 fatty acids", INK)
    tag(d, "kink", 106, 76, (gx + 64, gy + 57), "R", width=40)
    # phospholipid: phosphate head + two fatty acid tails, one kinked (fig 3.2)
    hx, hy = 168, 46
    d.ellipse((hx - 13, hy - 13, hx + 13, hy + 13), fill=px.HEX(px.FAMILIES["red"][2]), outline=INK)
    tail(d, [(hx - 6, hy + 13), (hx - 6, hy + 78)])
    tail(d, [(hx + 6, hy + 13), (hx + 6, hy + 44), (hx + 18, hy + 74)])
    centred(d, hx, 8, "phospholipid", EDGE["purple"])
    tag(d, "phosphate head", hx + 30, 28, (hx + 12, hy - 4), "R", width=60)
    tag(d, "2 fatty acid tails", hx + 30, 76, (hx + 15, hy + 62), "R", width=60)
    # steroid: four fused carbon rings (cholesterol, fig 2.23)
    A, B, C, D = steroid_rings(d, 266, 66)
    centred(d, 300, 8, "steroid", EDGE["purple"])
    text(d, 256, 104, "4 fused rings", INK)
    text(d, 256, 113, "(cholesterol)", INK)
    return credit(im, d, "Based on OpenStax Anatomy and Physiology 2e, figs 2.21, 2.23 and 3.2 (lipids), CC BY 4.0")


# ---------- ch3-mem-p1: the plasma membrane (parts and layout as in figs 3.3 and 3.4) ----------

def membrane():
    W, H = 400, 176
    im, d = canvas(W, H)
    x0, x1 = 70, 330                 # membrane strip
    yo, yi = 62, 112                 # outer and inner head rows (centres)
    red = [px.HEX(c) for c in px.FAMILIES["red"]]
    blue = [px.HEX(c) for c in px.FAMILIES["blue"]]
    yel = [px.HEX(c) for c in px.FAMILIES["yellow"]]
    tailc = px.HEX(px.FAMILIES["bone"][0])
    proteins = {"glyco": (86, 104), "integral": (150, 172), "channel": (262, 296)}
    busy = lambda x: any(a - 3 <= x <= b + 3 for a, b in proteins.values()) or 206 <= x <= 214

    # phospholipids: heads out, two tails each pointing in (fig 3.3)
    for x in range(x0, x1, 7):
        if busy(x):
            continue
        for y, sgn in ((yo, 1), (yi, -1)):
            d.line((x - 1, y + sgn * 3, x - 1, y + sgn * 21), fill=tailc)
            d.line((x + 1, y + sgn * 3, x + 1, y + sgn * 21), fill=tailc)
            d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=red[1], outline=INK)
    # cholesterol between the tails of the outer layer (yellow rings, fig 3.4)
    for cy in (72, 80):
        d.rectangle((207, cy, 213, cy + 6), fill=yel[2], outline=INK)

    def protein(a, b, top, bot, pore=False):
        d.rounded_rectangle((a, top, b, bot), radius=5, fill=blue[2], outline=INK)
        if pore:
            m = (a + b) // 2
            d.rectangle((m - 2, top, m + 2, bot), fill=px.BG)
            d.line((m - 3, top + 1, m - 3, bot - 1), fill=INK)
            d.line((m + 3, top + 1, m + 3, bot - 1), fill=INK)
    a, b = proteins["glyco"]
    protein(a, b, yo - 8, yi + 6)
    # its carbohydrate chain: a branched string of small beads on the outside (fig 3.4)
    chain = [(95, 50), (95, 44), (95, 38), (95, 32), (90, 27), (85, 23), (100, 27), (105, 23), (110, 19)]
    for (xa, ya), (xb, yb) in zip(chain[:4], chain[1:5]):
        d.line((xa, ya, xb, yb), fill=INK)
    d.line((95, 32, 100, 27), fill=INK)
    d.line((100, 27, 110, 19), fill=INK)
    for cx, cy in chain:
        d.ellipse((cx - 2, cy - 2, cx + 2, cy + 2), fill=blue[1], outline=INK)
    protein(*proteins["integral"], yo - 6, yi + 8)
    protein(*proteins["channel"], yo - 6, yi + 8, pore=True)
    # peripheral protein: on the inner surface, not crossing the bilayer
    d.rounded_rectangle((116, yi + 2, 140, yi + 18), radius=6, fill=blue[2], outline=INK)

    text(d, x0, 6, "extracellular fluid", GREY)
    text(d, x0, H - 12, "cytoplasm", GREY)
    ox = 28                           # room for the left labels
    im2, d = canvas(W + ox, H)
    im2.paste(im, (ox, 0))
    im = im2
    S = lambda x, y: (x + ox, y)
    # labels (spots on the drawn parts)
    tag(d, "glycoprotein (glycocalyx)", ox + 62, 24, S(88, 26), "L", width=80)
    tag(d, "phospholipid bilayer", ox + 62, 82, S(x0 + 1, 86), "L", width=80)
    tag(d, "peripheral protein", ox + 62, 130, S(118, yi + 14), "L", width=80)
    tag(d, "integral protein", ox + 180, 142, S(166, yi + 8), "R", width=80)
    tag(d, "cholesterol", ox + 224, 34, S(210, 73), "R", width=60)
    tag(d, "channel protein", ox + 336, 132, S(279, 100), "R", width=60)
    tag(d, "hydrophilic heads", ox + 336, 92, S(325, yi), "R", width=60)
    return credit(im, d, "Based on OpenStax Anatomy and Physiology 2e, figs 3.3 and 3.4 (plasma membrane), CC BY 4.0")


# ---------- ch3-tr-p1: a red blood cell in three solutions (fig 3.8, bottom row) ---------------

def raw_cut(fig, crop, k, paint=(), colour=(206, 30, 30)):
    """A figure crop pixelated without the label cleaner (for small drawings it would wipe);
    grey text pixels inside the `paint` boxes (fig px) take `colour` first (text inside a shape)."""
    img = Image.open(os.path.join(os.path.dirname(HERE).rsplit("/tools", 1)[0], "figs", fig + ".jpg")).convert("RGB")
    rgb = np.asarray(img).copy()
    import cv2
    hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)
    for x0, y0, x1, y1 in paint:                         # dark or grey text pixels, not the paper
        sub = rgb[y0:y1, x0:x1]
        h = hsv[y0:y1, x0:x1]
        white = (h[..., 1] < 40) & (h[..., 2] > 225)
        sub[~white & ((h[..., 1] < 160) | (h[..., 2] < 200))] = colour
    hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)
    rgb[(hsv[..., 1] < 60) & (hsv[..., 2] > 150)] = 255     # soft grey shadows and JPEG haze: paper
    c = Image.fromarray(rgb).crop(crop)
    big = c.resize((round(c.width * k), round(c.height * k)), Image.LANCZOS)
    small, _ = px.pixelize(big, F, 1, leaders=False, merge=6, flat_skin=False)
    p = np.pad(small, 1, mode="edge")                   # lone outline specks inside a fill
    nb = np.stack([p[:-2, 1:-1], p[2:, 1:-1], p[1:-1, :-2], p[1:-1, 2:]], -1)
    lone = (small == px.LOUT) & (nb == nb[..., :1]).all(-1) & (nb[..., 0] > px.LOUT)
    small[lone] = nb[..., 0][lone]
    return Image.fromarray(px.to_rgb(small))


def tonicity():
    cells = [("hypotonic", (386, 206, 480, 279), [(420, 222, 470, 264)], "water moves in:", "the cell swells"),
             ("isotonic", (231, 206, 320, 279), [(262, 230, 312, 266)], "no net water", "movement"),
             ("hypertonic", (66, 206, 148, 279), [], "water moves out:", "the cell shrivels")]
    cw = 112
    W, H = cw * 3 + 8, 124
    im, d = canvas(W, H)
    for i, (name, crop, paint, l1, l2) in enumerate(cells):
        x = 4 + i * cw
        art = raw_cut("3.8", crop, 2.7, paint)
        centred(d, x + cw // 2, 4, name, EDGE["purple"])
        im.paste(art, (x + (cw - art.width) // 2, 16))
        centred(d, x + cw // 2, 16 + art.height + 6, l1, INK)
        centred(d, x + cw // 2, 16 + art.height + 14, l2, INK)
    centred(d, W // 2, H - 10, "yellow arrows: water in    green arrows: water out", GREY)
    return credit(im, d, OS.format("3.8"))


# ---------- ch4-ct-p1: areolar connective tissue (fig 4.12, the drawing) ------------------------

def soft_art(fig, crop, k, recolor=(), blur=5, merge=25):
    """A soft painted figure as pixel art: hand-unified colour families (recolor: list of
    (hue_lo, hue_hi, sat_min, val_max, hex)), a light median blur, outlines only where two
    colour families meet. Returns (art, to_art)."""
    import cv2
    c = clean_figure(fig, crop).copy()
    hsv = cv2.cvtColor(c, cv2.COLOR_RGB2HSV_FULL).astype(np.float32)
    h, sat, val = hsv[..., 0] * 360 / 256, hsv[..., 1] / 255, hsv[..., 2] / 255
    for lo, hi, smin, vmax, hx in recolor:
        c[(h > lo) & (h < hi) & (sat > smin) & (val < vmax)] = px.HEX(hx)
    c = cv2.medianBlur(c, blur)
    big = Image.fromarray(c).resize((round(c.shape[1] * k), round(c.shape[0] * k)), Image.LANCZOS)
    small, _ = px.pixelize(big, F, 1, leaders=False, merge=merge, flat_skin=False, lines=False, inner=True)
    art = Image.fromarray(px.to_rgb(small))
    s = art.width / c.shape[1]
    return art, (lambda x, y: (int(round((x - crop[0]) * s)), int(round((y - crop[1]) * s))))


def areolar():
    crop = (160, 4, 597, 378)
    art, f2a = soft_art("4.12", crop, 2.1, recolor=[(40, 110, 0.25, 0.8, "#68a65a"),     # elastic fibres
                                                     (150, 215, 0.15, 0.85, "#7c9ae0"),   # fibroblast
                                                     (250, 335, 0.10, 1.0, "#bba3d9")])   # mesenchymal cell
    m = 78
    W, H = art.width + 2 * m, art.height + 8
    im, d = canvas(W, H)
    P = paste(im, art, m, 4)
    S = lambda x, y: P(f2a(x, y))
    # spots: the far ends of fig 4.12's own leaders
    tag(d, "reticular fibers", m - 6, 20, S(257, 37), "L", width=66)
    tag(d, "elastic fibers", m - 6, 150, S(256, 222), "L", width=66)
    tag(d, "fibroblast", m - 6, 210, S(340, 310), "L", width=66)
    tag(d, "adipocyte", W - m + 6, 70, S(385, 113), "R", width=66)
    tag(d, "collagen fibers", W - m + 6, 124, S(490, 188), "R", width=66)
    tag(d, "macrophage", W - m + 6, 218, S(488, 320), "R", width=66)
    return credit(im, d, OS.format("4.12"))


# ---------- ch3-ps-p1: translation at the ribosome (shapes and layout of fig 3.28, last step) --

def poly_n(cx, cy, r, n, rot=0):
    import math
    return [(cx + r * math.cos(math.radians(rot + 360 * k / n)), cy + r * math.sin(math.radians(rot + 360 * k / n)))
            for k in range(n)]


def translation():
    s, ox, oy = 0.55, 84, -360
    P = lambda x, y: (int(ox + x * s), int(oy + y * s))
    R = lambda r: int(r * s)
    W, H = 84 + int(500 * s) + 88, int(975 * s) - 360 + 14
    im, d = canvas(W, H)
    fam = lambda f, t=1: px.HEX(px.FAMILIES[f][t])
    peach = px.HEX("#f7e7b4")
    # ribosome: large subunit above the mRNA, small subunit below it
    x0, y0 = P(104, 728)
    x1, y1 = P(360, 905)
    d.ellipse((x0, y0, x1, y1), fill=peach, outline=INK)
    x0, y0 = P(160, 905)
    x1, y1 = P(305, 965)
    d.ellipse((x0, y0, x1, y1), fill=peach, outline=INK)
    # tRNAs (fig 3.28: the empty one leaving on the left, one holding the chain, one arriving)
    def trna(cx, cy, colour, rot, anti):
        import math
        w, h = R(46), R(92)
        pts = [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]
        c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        x, y = P(cx, cy)
        d.polygon([(x + a * c - b * sn, y + a * sn + b * c) for a, b in pts], fill=colour, outline=INK)
        bx, by = x - (h / 2 - 8) * sn, y + (h / 2 - 8) * c      # anticodon at the bottom end
        d.text((bx - FONT.getlength(anti) / 2 + 1, by - 6), anti, font=FONT, fill=INK)
    trna(158, 860, fam("green", 2), -10, "UAC")
    trna(228, 868, fam("blue", 2), 0, "AAA")
    trna(285, 878, fam("rim", 1), 15, "GCU")
    # mRNA: codon boxes, AUG UUU CGA under the ribosome
    ym0, ym1 = P(0, 917)[1], P(0, 945)[1]
    xs = list(range(50, 490, 40))
    for x in xs:
        a, b = P(x, 0)[0], P(x + 38, 0)[0]
        d.rectangle((a, ym0, b, ym1), fill=fam("red", 2), outline=INK)
    for x, t in ((170, "AUG"), (210, "UUU"), (250, "CGA")):
        a, b = P(x, 0)[0], P(x + 38, 0)[0]
        d.text(((a + b) // 2 - FONT.getlength(t) // 2 + 1, ym0 + 3), t, font=FONT, fill=INK)
    text(d, P(20, 0)[0], ym0 + 5, "5'", INK)
    text(d, P(492, 0)[0], ym0 + 5, "3'", INK)
    # amino acids: Met - Phe on the middle tRNA (the growing chain), Arg arriving
    links = [((212, 735), (210, 778)), ((214, 818), (216, 826)), ((305, 818), (300, 836))]
    for a, b in links:
        d.line((P(*a), P(*b)), fill=INK, width=2)
    for (cx, cy), n, f, t in (((212, 712), 7, ("red", 2), "MET"), ((205, 800), 5, ("purple", 2), "PHE"),
                              ((318, 800), 7, ("yellow", 2), "ARG")):
        d.polygon(poly_n(*P(cx, cy), R(26), n, -90), fill=fam(*f), outline=INK)
        x, y = P(cx, cy)
        d.text((x - FONT.getlength(t) // 2 + 1, y - 6), t, font=FONT, fill=INK)
    # labels: parts named in fig 3.28 (its first step labels the same shapes)
    tag(d, "polypeptide chain", W - 84, 8, P(236, 708), "R", width=80)
    tag(d, "ribosome", 76, 60, P(120, 800), "L", width=70)
    tag(d, "mRNA", 76, ym1 + 10, P(70, 946), "L", width=70)
    tag(d, "amino acid", W - 84, 44, P(338, 790), "R", width=80)
    tag(d, "tRNA", W - 84, 70, P(316, 850), "R", width=80)
    tag(d, "anticodon", W - 84, 96, P(300, 903), "R", width=80)
    tag(d, "codon", W - 84, ym1 + 10, P(270, 946), "R", width=80)
    a, b = P(250, 0)[0], P(288, 0)[0]
    d.rectangle((a - 1, ym0 - 2, b + 1, ym1 + 2), outline=INK)
    return credit(im, d, "Based on OpenStax Anatomy and Physiology 2e, fig 3.28, CC BY 4.0")


# ---------- ch3-nuc-p1: DNA packaging, small to large (the stages of fig 3.22) ------------------

def helix(d, x0, x1, yc, amp, period, rungs=True, c1=None, c2=None):
    import math
    c1 = c1 or px.HEX(px.FAMILIES["blue"][1])
    c2 = c2 or px.HEX(px.FAMILIES["blue"][0])
    a = [(x, yc + amp * math.sin(2 * math.pi * (x - x0) / period)) for x in range(x0, x1 + 1)]
    b = [(x, yc - amp * math.sin(2 * math.pi * (x - x0) / period)) for x in range(x0, x1 + 1)]
    if rungs:
        cols = [px.HEX(px.FAMILIES[f][1]) for f in ("red", "green", "yellow", "purple")]
        for i, x in enumerate(range(x0 + 2, x1 - 1, 4)):
            ya, yb = a[x - x0][1], b[x - x0][1]
            if abs(ya - yb) > 2:
                d.line((x, min(ya, yb) + 1, x, max(ya, yb) - 1), fill=cols[i % 4])
    d.line(a, fill=c1, width=2)
    d.line(b, fill=c2, width=2)


def histone(d, cx, cy, r=6):
    grey = [px.HEX(c) for c in px.FAMILIES["grey"]]
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=grey[2], outline=INK)
    d.line((cx - r + 1, cy - 2, cx + r - 1, cy + 1), fill=px.HEX(px.FAMILIES["blue"][1]), width=2)  # DNA wrapped on


def packaging():
    W, H = 420, 140
    im, d = canvas(W, H)
    cy = 58
    # 1 double helix
    helix(d, 8, 84, cy, 9, 38)
    # 2 nucleosomes: DNA (a thin strand) linking histone beads
    xs = [118, 140, 162, 184]
    d.line((98, cy, 200, cy), fill=px.HEX(px.FAMILIES["blue"][1]), width=1)
    for x in xs:
        histone(d, x, cy)
    # 3 chromatin fibre: nucleosomes coiled into a thick fibre
    for i in range(9):
        histone(d, 232 + i * 7, cy - 6 + (6 if i % 2 else 0), 6)
    # 4 condensed chromosome: two sister chromatids joined at the centromere (fig 3.22, 3.31)
    blue = [px.HEX(c) for c in px.FAMILIES["blue"]]
    cx = 362
    ends = [(cx + dx * 14, cy - 30) for dx in (-1, 1)] + [(cx + dx * 16, cy + 34) for dx in (-1, 1)]
    for colour, w in ((INK, 9), (blue[1], 7)):          # outline pass, then fill: one smooth X
        for e in ends:
            d.line(((cx, cy), e), fill=colour, width=w)
            r = w / 2
            d.ellipse((e[0] - r, e[1] - r, e[0] + r, e[1] + r), fill=colour)
    d.ellipse((cx - 3, cy - 3, cx + 3, cy + 3), fill=px.HEX(px.FAMILIES["yellow"][1]), outline=INK)
    for x0, x1 in ((88, 96), (204, 222), (300, 330)):
        arrow(d, [(x0, cy), (x1, cy)])
    for x, l1, l2 in ((46, "DNA double", "helix"), (151, "nucleosomes", "(beads)"), (260, "chromatin", "fiber"),
                      (362, "chromosome", "(condensed)")):
        centred(d, x, 104, l1, INK)
        centred(d, x, 112, l2, GREY)
    tag(d, "histone", 158, 20, (162, cy - 5), "R", width=50)
    centred(d, W // 2, 128, "small  >  >  >  large", GREY)
    return credit(im, d, "Based on OpenStax Anatomy and Physiology 2e, fig 3.22 (DNA packaging), CC BY 4.0")


# ---------- ch3-nuc-p2: a replication fork (layout of fig 3.24; fragments and ligase per 3.3) --

def fork():
    W, H = 430, 182
    im, d = canvas(W, H)
    blue = px.HEX(px.FAMILIES["blue"][0])
    new = px.HEX(px.FAMILIES["red"][1])
    yel = [px.HEX(c) for c in px.FAMILIES["yellow"]]
    yt, yb, ym = 52, 132, 92                     # top template, bottom template, parent axis
    helix(d, 10, 118, ym, 10, 36)
    # the two old (template) strands, separated at the fork
    d.line([(118, ym - 4), (150, yt), (414, yt)], fill=blue, width=2)
    d.line([(118, ym + 4), (150, yb), (414, yb)], fill=blue, width=2)
    # leading strand: one continuous new strand, built toward the fork
    d.line([(176, yt + 8), (414, yt + 8)], fill=new, width=2)
    arrow(d, [(214, yt + 22), (184, yt + 22)], new)
    # lagging strand: short Okazaki fragments, each built away from the fork
    frags = [(166, 212), (222, 276), (282, 340), (346, 412)]
    for a, b in frags:
        d.line([(a, yb - 8), (b, yb - 8)], fill=new, width=2)
    arrow(d, [(222, yb - 24), (252, yb - 24)], new)
    # DNA polymerase on each new strand (yellow, as in fig 3.24)
    for cx, cy in ((186, yt + 4), (200, yb - 4)):
        d.rounded_rectangle((cx - 12, cy - 10, cx + 12, cy + 10), radius=6, fill=yel[2], outline=INK)
        d.line([(cx - 12, cy), (cx + 12, cy)], fill=blue, width=2)
    # DNA ligase sealing the gap between two fragments
    lx = 279
    d.ellipse((lx - 7, yb - 15, lx + 7, yb - 1), fill=px.HEX(px.FAMILIES["green"][2]), outline=INK)
    # helicase: the wedge that opens the strands at the fork
    pur = px.HEX(px.FAMILIES["purple"][1])
    d.polygon([(124, ym), (146, ym - 9), (146, ym + 9)], fill=pur, outline=INK)
    tag(d, "replication fork", 96, 150, (121, ym + 6), "L", width=90)
    tag(d, "helicase", 182, 82, (146, ym), "R", width=60)
    tag(d, "DNA polymerase", 198, 10, (186, yt - 6), "R", width=90)
    tag(d, "leading strand", 300, 30, (300, yt + 8), "R", width=90)
    tag(d, "lagging strand", 300, 160, (372, yb - 8), "R", width=90)
    tag(d, "DNA polymerase", 120, 168, (192, yb + 6), "R", width=90)
    tag(d, "Okazaki fragments", 300, 96, (310, yb - 9), "R", width=90)
    tag(d, "DNA ligase", 226, 152, (lx, yb - 1), "R", width=70)
    text(d, 6, 6, "old strands", blue)
    text(d, 6, 14, "new strands", new)
    return credit(im, d, "Based on OpenStax Anatomy and Physiology 2e, fig 3.24 and section 3.3, CC BY 4.0")


# ---------- u1-fn-p1: the path of a protein made for export (reading text, OpenStax 3.2-3.3) ---

def protein_path():
    W = 416
    bw, gap = 118, 25
    steps = [("1 nucleus", "DNA holds the recipe; mRNA carries it out", "purple"),
             ("2 ribosome, rough ER", "links amino acids into a protein; the ER folds it", "blue"),
             ("3 vesicle", "carries the protein to the Golgi", "cream"),
             ("4 Golgi apparatus", "modifies, sorts and packages it", "green"),
             ("5 vesicle", "ships it to the cell surface", "cream"),
             ("6 plasma membrane", "the vesicle fuses and releases the protein", "red")]
    im, d = canvas(W, 170)
    xs = [6, 6 + bw + gap, 6 + 2 * (bw + gap)]
    hs = [box(d, x, 8, bw, t, b, c) for (t, b, c), x in zip(steps[:3], xs)]
    y2 = 8 + max(hs) + 24
    hs += [box(d, x, y2, bw, t, b, c) for (t, b, c), x in zip(steps[3:], xs[::-1])]
    pos = [(x, 8) for x in xs] + [(x, y2) for x in xs[::-1]]
    for i in range(5):
        (x0, y0), (x1, y1) = pos[i], pos[i + 1]
        if y0 == y1:                                   # same row: across
            ya = y0 + min(hs[i], hs[i + 1]) // 2
            if x1 > x0:
                arrow(d, [(x0 + bw, ya), (x1 - 1, ya)])
            else:
                arrow(d, [(x0 - 1, ya), (x1 + bw, ya)])
        else:                                          # down to the next row
            arrow(d, [(x0 + bw // 2, y0 + hs[i]), (x1 + bw // 2, y1 - 1)])
    bottom = max(p[1] + h for p, h in zip(pos, hs)) + 6
    im = im.crop((0, 0, W, bottom))
    return credit(im, d, "Based on OpenStax Anatomy and Physiology 2e, sections 3.2-3.3 (the endomembrane system)")


# ---------- ch3-diff-p1: stem cell potency, most to least (fig 3.36 cells; ranks per 3.6) -------

def potency():
    rows = [("totipotent", "anything, even the placenta: the fertilized egg (zygote)", ("3.36", (275, 65, 430, 220), 0.9)),
            ("pluripotent", "any body cell, not the placenta: embryonic stem cells", ("3.36", (85, 440, 610, 565), 0.75)),
            ("multipotent", "several related types in one family: adult stem cells", ("3.36", (22, 726, 688, 806), 0.9)),
            ("oligopotent", "only a few cell types", None),
            ("unipotent", "just one cell type", None),
            ("specialized cells", "finished types such as lung, heart muscle, red blood cells, skin and neurons", None)]
    W = 400
    im, d = canvas(W, 380)
    y, cx = 6, 104
    for i, (name, note, cut) in enumerate(rows):
        if cut:
            art, _ = fig_art(cut[0], cut[1], cut[2])
            im.paste(art, (cx - art.width // 2, y))
            h = art.height
        else:
            if i < len(rows) - 1:
                d.line((cx, y, cx, y + 14), fill=INK)      # the line of descent runs on
            h = 14
        text(d, 216, y + h // 2 - 7, name, EDGE["purple"])
        for j, l in enumerate(_wrap_all(note, 178)):
            text(d, 216, y + h // 2 + 2 + 7 * j, l, INK)
            low = y + h // 2 + 2 + 7 * j + 7
        y += h
        if i < len(rows) - 1:
            arrow(d, [(cx, y + 2), (cx, y + 12)])
            y += 15
    im = im.crop((0, 0, W, max(y, low) + 6))
    return credit(im, d, "Cells adapted from OpenStax Anatomy and Physiology 2e, fig 3.36, CC BY 4.0; ranks from section 3.6")


BUILDERS = {"ch3-diff-p1": potency, "u1-fn-p1": protein_path, "ch3-nuc-p2": fork, "ch3-nuc-p1": packaging, "ch3-ps-p1": translation, "ch4-ct-p1": areolar, "ch3-tr-p1": tonicity, "ch3-mem-p1": membrane, "ch2-org-p1": lipids, "ch2-inorg-p1": ph_scale, "ch1-ser-p1": ser_balloon, "ch2-atom-p1": atom, "ch2-bond-p1": water, "ch2-rxn-p1": reactions}
