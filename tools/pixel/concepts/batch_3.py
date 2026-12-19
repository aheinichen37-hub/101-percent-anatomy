"""Reading pictures for batch 3 (Units 4-5). v1.0.0.

Labeled figure panels: the label-free OpenStax figure (clean.py, hand fixes in
specs/figures-batch-3.json), pixelated, with spots read from the figure's own leader lines
(fig px, noted at each spot) or, where marked "drawn", from the drawn structure itself.
"""
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "concepts"))
from build_concept import canvas, box, arrow, credit, FONT, INK, GREY, FILL, EDGE, _wrap_all  # noqa
from batch_2 import fig_art, tag, paste, text, centred, OS  # noqa: E402
import cv2  # noqa: E402
import numpy as np  # noqa: E402
from PIL import Image  # noqa: E402
import pixelize as px  # noqa: E402
from clean import clean_figure  # noqa: E402


def painted_art(fig, crop, k, paints=(), merge=10):
    """fig_art with hand colour fixes first: paints = [(poly in fig px or None, hue, sat, val, hex)]
    (hue in 0-360, sat/val 0-1 windows), for soft figures whose parts share one colour family."""
    c = clean_figure(fig, crop).copy()
    hsv = cv2.cvtColor(c, cv2.COLOR_RGB2HSV_FULL).astype(np.float32)
    h, sv, vv = hsv[..., 0] * 360 / 256, hsv[..., 1] / 255, hsv[..., 2] / 255
    for poly, hue, sat, val, hx in paints:
        sel = (h >= hue[0]) & (h <= hue[1]) & (sv >= sat[0]) & (sv <= sat[1]) & (vv >= val[0]) & (vv <= val[1])
        if poly:
            m = np.zeros(sel.shape, np.uint8)
            cv2.fillPoly(m, [np.int32([(x - crop[0], y - crop[1]) for x, y in poly])], 1)
            sel &= m > 0
        c[sel] = px.HEX(hx)
    hh, ww = c.shape[:2]
    big = Image.fromarray(c).resize((round(ww * k), round(hh * k)), Image.LANCZOS)
    small, _ = px.pixelize(big, 3, 1, leaders=False, merge=merge, flat_skin=False)
    art = Image.fromarray(px.to_rgb(small))
    s = art.width / ww
    return art, (lambda x, y: (int(round((x - crop[0]) * s)), int(round((y - crop[1]) * s))))


# ---------- ch5-acc-p1: a hair follicle in the skin (fig 5.11) ----------------------------------

def hair_follicle():
    crop = (0, 10, 410, 677)
    art, f2a = fig_art("5.11", crop, 1.5)
    m = 92
    W, H = art.width + 2 * m, art.height + 30
    im, d = canvas(W, H)
    P = paste(im, art, m, 4)
    S = lambda x, y: P(f2a(x, y))
    # spots: far ends of fig 5.11's leaders, except the hair root (drawn: the hair inside the
    # follicle, below the skin, as the reading defines it)
    tag(d, "hair shaft", W - m + 6, 140, S(238, 255), "R", width=84)
    tag(d, "sebaceous gland", W - m + 6, 205, S(345, 358), "R", width=84)
    tag(d, "hair root", W - m + 6, 260, S(284, 440), "R", width=84)
    tag(d, "hair papilla", W - m + 6, 318, S(308, 627), "R", width=84)
    tag(d, "arrector pili muscle", m - 6, 200, S(178, 433), "L", width=84)
    tag(d, "hair bulb", m - 6, 280, S(262, 605), "L", width=84)
    y = art.height + 10
    text(d, 4, y, "hair layers, inside out: medulla, cortex, cuticle", GREY)
    text(d, 4, y + 9, "(fig 5.11 brackets them on the shaft)", GREY)
    return credit(im, d, OS.format("5.11"))


# ---------- ch5-acc-p2: a fingernail from above and in side section (fig 5.13) -----------------

def nail():
    skin = (None, (8, 45), (0.25, 0.75), (0.25, 0.5), "#8a5a3c")       # dark skin: not outline
    nail_poly = [(180, 130), (247, 130), (250, 140), (249, 215), (243, 229), (230, 235), (195, 235),
                 (183, 228), (178, 215), (179, 140)]                  # the nail as drawn (top view)
    lun_poly = [(184, 212), (200, 205), (232, 205), (247, 212), (245, 226), (232, 232), (196, 232), (185, 226)]
    top, t2a = painted_art("5.13", (150, 100, 285, 350), 1.5,
                           [(nail_poly, (0, 360), (0, 1), (0.55, 1), "#e3a0a4"),
                            (lun_poly, (0, 360), (0, 1), (0.55, 1), "#f3c6c4"), skin])
    side, s2a = painted_art("5.13", (630, 160, 940, 320), 1.8, [skin])
    m, gap = 70, 20
    W = m + top.width + gap + side.width + 70
    H = max(top.height, side.height + 60) + 22
    im, d = canvas(W, H)
    T = paste(im, top, m, 16)
    sx = m + top.width + gap
    Sd = paste(im, side, sx, 60)
    centred(d, m + top.width // 2, 6, "from above", GREY)
    centred(d, sx + side.width // 2, 6, "side section", GREY)
    # spots: far ends of fig 5.13's leaders ("nail body" on the top view is the figure's "Nail")
    tag(d, "nail body", m - 6, 50, T(t2a(212, 152)), "L", width=62)
    tag(d, "lunula", m - 6, 110, T(t2a(212, 206)), "L", width=62)
    tag(d, "eponychium", m - 6, 140, T(t2a(212, 228)), "L", width=62)
    tag(d, "eponychium", sx + 70, 26, Sd(s2a(791, 188)), "R", width=70)
    tag(d, "lunula", sx + 150, 26, Sd(s2a(828, 190)), "R", width=70)
    tag(d, "nail body", sx + side.width + 4, 44, Sd(s2a(860, 193)), "R", width=60)
    return credit(im, d, OS.format("5.13"))


# ---------- ch4-epi-p1: the main epithelia, each with one place it is found (fig 4.8) ----------

def epithelia():
    rows = [("simple squamous", "air sacs of the lungs", (85, 88, 322, 127)),
            ("simple cuboidal", "kidney tubules", (85, 203, 322, 257)),
            ("simple columnar", "digestive tract", (85, 323, 322, 484)),
            ("pseudostratified columnar", "trachea (ciliated)", (85, 553, 322, 702)),
            ("stratified squamous", "esophagus and mouth", (85, 758, 322, 842)),
            ("transitional", "urinary bladder", (85, 1288, 322, 1422))]
    k, cw = 1.75, 150                             # one scale for all, so sizes compare
    W = cw * 2 + 8
    arts = [fig_art("4.8", crop, k)[0] for _, _, crop in rows]
    im, d = canvas(W, 600)
    y0 = 4
    for r in range(3):
        ih = max(a.height for a in arts[2 * r:2 * r + 2])
        for col in range(2):
            i = 2 * r + col
            name, where, _ = rows[i]
            art, x0 = arts[i], 4 + col * cw
            im.paste(art, (x0 + (cw - art.width) // 2, y0 + ih - art.height))
            text(d, x0 + 3, y0 + ih + 5, name, EDGE["purple"])
            text(d, x0 + 3, y0 + ih + 13, where, INK)
        y0 += ih + 28
    im = im.crop((0, 0, W, y0 + 12))
    d = __import__("PIL.ImageDraw", fromlist=["ImageDraw"]).Draw(im)
    d.fontmode = "1"
    text(d, 4, im.height - 9, "each sits on a basement membrane", GREY)
    return credit(im, d, OS.format("4.8") + "; places from the same figure")


def panels(cuts, k, cw, notes_w, credit_text, title_col=EDGE["purple"]):
    """A row of figure cuts, each with a title and a short note under it."""
    arts = [fig_art(f, c, k)[0] for _, _, (f, c) in cuts]
    ih = max(a.height for a in arts)
    W = cw * len(cuts) + 8
    im, d = canvas(W, ih + 60)
    low = 0
    for i, ((name, note, _), art) in enumerate(zip(cuts, arts)):
        x0 = 4 + i * cw
        im.paste(art, (x0 + (cw - art.width) // 2, 4))
        text(d, x0 + 3, ih + 10, name, title_col)
        for j, l in enumerate(_wrap_all(note, notes_w)):
            text(d, x0 + 3, ih + 19 + 7 * j, l, INK)
            low = max(low, ih + 26 + 7 * j)
    im = im.crop((0, 0, W, low + 6))
    return credit(im, d, credit_text)


# ---------- ch4-typ-p1: the four tissue types (cell drawings of fig 4.3, places from fig 4.2) --

def tissue_types():
    cuts = [("epithelial", "skin surface (epidermis)", ("4.3", (215, 162, 433, 378))),
            ("connective", "blood, bone, fat, tendons", ("4.3", (643, 520, 769, 645))),
            ("muscle", "skeletal muscle moves the skeleton", ("4.3", (357, 520, 484, 645))),
            ("nervous", "brain, spinal cord and nerves", ("4.3", (455, 162, 671, 378)))]
    return panels(cuts, 0.95, 92, 86, "Cells adapted from OpenStax Anatomy and Physiology 2e, fig 4.3; places from fig 4.2, CC BY 4.0")


# ---------- ch4-mus-p1: skeletal, cardiac and smooth muscle (cell drawings of fig 4.3) ---------

def muscle_types():
    cuts = [("skeletal", "long striated fibers with many nuclei; voluntary", ("4.3", (357, 520, 484, 645))),
            ("cardiac", "branching striated cells joined by intercalated discs; heart only", ("4.3", (215, 520, 341, 645))),
            ("smooth", "spindle-shaped cells, one nucleus each, no striations", ("4.3", (785, 520, 912, 645)))]
    return panels(cuts, 3.0, 132, 124, OS.format("4.3"))


# ---------- ch4-nerv-p1: a neuron (fig 4.19) and the glial cells of the CNS (fig 4.20) ---------

def nervous():
    """The neuron only: the glial drawing of fig 4.20 does not survive pixelation (thin dark
    processes merge into black masses), so the glia are left out and reported."""
    n_crop = (135, 270, 800, 560)
    paper = (None, (0, 360), (0, 0.10), (0.9, 1), "#ffffff")
    micro = ([(440, 200), (850, 200), (850, 302), (440, 302)], (0, 360), (0, 1), (0, 1), "#ffffff")
    neu, n2a = painted_art("4.19", n_crop, 1.5, [micro, paper], merge=6)
    m = 70
    W, H = neu.width + 2 * m, neu.height + 10
    im, d = canvas(W, H)
    N = paste(im, neu, m, 4)
    # synapse and dendrites: fig 4.19's leaders ("contact with other cells"); axon and cell
    # body drawn (the figure brackets the axon and labels the nucleus inside the cell body)
    tag(d, "synapse (contact with other cells)", m - 6, 8, N(n2a(197, 288)), "L", width=62)
    tag(d, "axon", m - 6, 110, N(n2a(300, 500)), "L", width=62)
    tag(d, "cell body", W - m + 6, 30, N(n2a(585, 418)), "R", width=62)
    tag(d, "dendrites", W - m + 6, 120, N(n2a(725, 487)), "R", width=62)
    return credit(im, d, "Adapted from OpenStax Anatomy and Physiology 2e, fig 4.19, CC BY 4.0")


# tissue_types and muscle_types are held: the fig 4.3 cell drawings are too small and busy to
# read as pixel art (striations and dendrites turn to dark blobs). Not shipped.
BUILDERS = {"ch4-nerv-p1": nervous, "ch4-epi-p1": epithelia, "ch5-acc-p1": hair_follicle, "ch5-acc-p2": nail}
