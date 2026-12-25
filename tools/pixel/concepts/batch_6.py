import os, sys
import cv2
import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from build_concept import canvas, arrow, credit, FONT, INK, GREY, EDGE, px, _wrap_all
from clean import clean_figure

CC = "Adapted from OpenStax Anatomy and Physiology 2e, "


def flat(fig, box, colours, ink=110):
    """A cut of a cleaned line drawing, 1:1, snapped to the drawing's own flat colours."""
    x0, y0, x1, y1 = box
    q = clean_figure(fig)[y0:y1, x0:x1].astype(np.int32)
    pal = [(36, 22, 38), (255, 255, 255)] + colours
    k = np.argmin(np.stack([((q - np.array(c)) ** 2).sum(-1) for c in pal]), 0)
    k[q.mean(-1) < ink] = 0
    art = np.array(pal, np.uint8)[k]
    n, cc = cv2.connectedComponents((k == 1).astype(np.uint8), connectivity=4)
    edge = np.unique(np.concatenate([cc[0], cc[-1], cc[:, 0], cc[:, -1]]))
    art[np.isin(cc, edge[edge > 0])] = px.BG
    return Image.fromarray(art)


def label(d, text, at, to, width=80):
    """Text at `at` (left edge), leader to the spot `to`."""
    lines = _wrap_all(text, width)
    for i, l in enumerate(lines):
        d.text((at[0], at[1] + 7 * i - 3), l, font=FONT, fill=INK)
    w = max(FONT.getlength(l) for l in lines)
    start = (at[0] + w + 2, at[1] + 2) if to[0] > at[0] + w else (at[0] - 2, at[1] + 2)
    d.line((start, to), fill=INK)
    d.rectangle((to[0] - 1, to[1] - 1, to[0], to[1]), fill=INK)


def foot():
    top = flat("8.19", (128, 262, 325, 768), [(180, 176, 180)])
    side = flat("8.19", (455, 118, 985, 302), [(180, 176, 180)])
    W = 90 + top.width + 90
    im, d = canvas(W, top.height + side.height + 44)
    im.paste(top, (90, 4))
    ox, oy = 90 - 128, 4 - 262
    for text, spot, y, left in (
            ("phalanges", (160, 335), 40, True), ("metatarsals", (178, 440), 150, True),
            ("medial cuneiform", (160, 515), 262, True), ("intermediate cuneiform", (181, 535), 300, True),
            ("navicular", (155, 573), 338, True), ("talus", (146, 640), 400, True),
            ("lateral cuneiform", (220, 541), 270, False), ("cuboid", (250, 601), 340, False),
            ("calcaneus", (228, 719), 455, False)):
        label(d, text, (4 if left else 90 + top.width + 6, y), (spot[0] + ox, spot[1] + oy))
    y0 = top.height + 24
    d.text((4, y0 - 6), "SIDE VIEW FROM THE MEDIAL SIDE", font=FONT, fill=EDGE["blue"])
    sx = (W - side.width) // 2 if side.width < W else 0
    if side.width > W - 8:
        side = side.resize((W - 8, round(side.height * (W - 8) / side.width)), Image.NEAREST)
        sx = 4
    im.paste(side, (sx, y0 + 2))
    k = side.width / 530
    spot = (sx + round((688 - 455) * k), y0 + 2 + round((252 - 118) * k))
    y = y0 + side.height + 6
    d.text((spot[0] - 60, y), "MEDIAL LONGITUDINAL ARCH", font=FONT, fill=INK)
    d.line(((spot[0], y - 1), spot), fill=INK)
    d.rectangle((spot[0] - 1, spot[1] - 1, spot[0], spot[1]), fill=INK)
    return credit(im, d, CC + "fig 8.19, CC BY 4.0")


def curves():
    skin = (167, 126, 99)
    col = flat("7.20", (722, 12, 885, 492), [skin, (110, 108, 110), (190, 188, 190)])
    W = 440
    im, d = canvas(W, 520)
    im.paste(col, (100, 4))
    ox, oy = 100 - 722, 4 - 12
    for text, spot, y in (("cervical: secondary curve", (785, 122), 96),
                          ("thoracic: primary curve", (758, 225), 200),
                          ("lumbar: secondary curve", (772, 345), 336),
                          ("sacral: primary curve", (760, 420), 418)):
        label(d, text, (4, y), (spot[0] + ox, spot[1] + oy), 88)
    y = 6
    for name, note, box in (("kyphosis", "upper back curves too far out", (376, 10, 456, 330)),
                            ("lordosis", "lower back curves too far in", (704, 10, 782, 330)),
                            ("scoliosis", "side-to-side curve", (12, 10, 130, 330))):
        cut = clean_figure("7.21")[box[1]:box[3], box[0]:box[2]]
        k = 150 * 3 / cut.shape[0]
        big = Image.fromarray(cut).resize((round(cut.shape[1] * k), 450), Image.LANCZOS)
        small, _ = px.pixelize(big, 3, 1, leaders=False, merge=6, dark_v=0.25, line_thresh=45)
        ic = Image.fromarray(px.to_rgb(small))
        im.paste(ic, (310 - ic.width // 2, y))
        d.text((354, y + 50), name.upper(), font=FONT, fill=EDGE["red"])
        for i, l in enumerate(_wrap_all(note, 78)):
            d.text((354, y + 62 + 7 * i), l, font=FONT, fill=GREY)
        y += 164
    return credit(im, d, CC + "figs 7.20 and 7.21, CC BY 4.0")


BUILDERS = {"ch7-vert-p2": curves, "ch8-leg-p3": foot}
