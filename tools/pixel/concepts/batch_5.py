import os, sys
import cv2
import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from build_concept import canvas, arrow, credit, FONT, INK, GREY, EDGE, REPO, F, px, _wrap_all
from clean import clean_figure

CC = "Adapted from OpenStax Anatomy and Physiology 2e, "


def _trim(art):
    a = np.asarray(art)
    ys, xs = np.nonzero((a != np.array(px.BG)).any(-1))
    return art.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))


def _pix(rgb, height, **kw):
    """Pixelate an RGB array to `height` art px."""
    kw = dict({"dark_v": 0.3, "line_thresh": 32}, **kw)
    k = height * F / rgb.shape[0]
    big = Image.fromarray(rgb).resize((round(rgb.shape[1] * k), height * F), Image.LANCZOS)
    small, _ = px.pixelize(big, F, 1, leaders=False, merge=6, **kw)
    return _trim(Image.fromarray(px.to_rgb(small)))


def cut(fig, box, height, **kw):
    """A cut of the label-free figure (specs/figures*.json)."""
    x0, y0, x1, y1 = box
    return _pix(np.ascontiguousarray(clean_figure(fig)[y0:y1, x0:x1]), height, **kw)


def cut_raw(fig, box, height, lines=(), wipe=(), thick=0, **kw):
    """A cut of the figure itself with only the dark leader pixels on `lines` painted out, so
    the drawing round a leader is left alone. lines / wipe in figure px."""
    rgb = np.ascontiguousarray(np.asarray(Image.open(os.path.join(REPO, "figs", fig + ".jpg")).convert("RGB")))
    dark = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY) < 130
    m = np.zeros(dark.shape, np.uint8)
    for a, b, c, d in lines:
        cv2.line(m, (a, b), (c, d), 255, 5)
    m = cv2.dilate((m & (dark * 255).astype(np.uint8)), np.ones((3, 3), np.uint8))
    rgb = cv2.inpaint(rgb, m, 3, cv2.INPAINT_TELEA)
    for a, b, c, d in wipe:
        rgb[b:d, a:c] = 255
    if thick:                                       # keep thin red lines (fractures, plates) visible
        hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)
        red = ((hsv[..., 0] > 150) | (hsv[..., 0] < 8)) & (hsv[..., 1] > 130)
        red = cv2.dilate(red.astype(np.uint8), np.ones((thick, thick), np.uint8)) > 0
        rgb[red] = (200, 30, 80)
    x0, y0, x1, y1 = box
    return _pix(rgb[y0:y1, x0:x1].copy(), height, **kw)


def lineart(fig, box, wipe=(), lines=()):
    """Line art copied 1:1 (one figure pixel = one art pixel), colours snapped to a few flat
    ones, so thin fracture and growth plate lines stay as drawn."""
    rgb = np.ascontiguousarray(np.asarray(Image.open(os.path.join(REPO, "figs", fig + ".jpg")).convert("RGB")))
    dark = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY) < 130
    m = np.zeros(dark.shape, np.uint8)
    for a, b, c, d in lines:
        cv2.line(m, (a, b), (c, d), 255, 5)
    m = cv2.dilate((m & (dark * 255).astype(np.uint8)), np.ones((3, 3), np.uint8))
    rgb = cv2.inpaint(rgb, m, 3, cv2.INPAINT_TELEA)
    for a, b, c, d in wipe:
        rgb[b:d, a:c] = 255
    x0, y0, x1, y1 = box
    q = rgb[y0:y1, x0:x1].astype(np.int32)
    src = [(30, 26, 30), (110, 105, 110), (185, 182, 185), (255, 255, 255), (252, 224, 198), (195, 45, 45), (214, 40, 110)]
    out = [INK, (0x6d, 0x66, 0x70), (0xb4, 0xac, 0xb6), (0xff, 0xff, 0xff), (0xfb, 0xdf, 0xc4), (0xd1, 0x2e, 0x3c), (0xd1, 0x2e, 0x6e)]
    k = np.argmin(np.stack([((q - np.array(c)) ** 2).sum(-1) for c in src]), 0)
    art = np.array(out, np.uint8)[k]
    # white outside the drawing becomes the paper colour
    white = (k == 3).astype(np.uint8)
    n, cc = cv2.connectedComponents(white, connectivity=4)
    edge = set(np.unique(np.concatenate([cc[0], cc[-1], cc[:, 0], cc[:, -1]]))) - {0}
    art[np.isin(cc, list(edge))] = px.BG
    return _trim(Image.fromarray(art))


def strip(items, cols, cell_w, icon_h, note_lines, arrows=True, numbered=True):
    """Grid of (icon, title, note)."""
    rows = (len(items) + cols - 1) // cols
    ch = icon_h + 14 + 7 * note_lines
    im, d = canvas(cell_w * cols + 8, rows * ch + 6)
    for i, (ic, title, note) in enumerate(items):
        x0, y0 = 4 + (i % cols) * cell_w, 4 + (i // cols) * ch
        if ic.width > cell_w - 12:
            k = (cell_w - 12) / ic.width
            ic = ic.resize((int(ic.width * k), int(ic.height * k)), Image.NEAREST)
        im.paste(ic, (x0 + (cell_w - ic.width) // 2, y0 + (icon_h - ic.height) // 2))
        y = y0 + icon_h + 2
        for l in _wrap_all((f"{i + 1} " if numbered else "") + title, cell_w - 8):
            d.text((x0 + 4, y - 3), l, font=FONT, fill=INK)
            y += 7
        for l in _wrap_all(note, cell_w - 8):
            d.text((x0 + 4, y - 2), l, font=FONT, fill=GREY)
            y += 7
        if arrows and i % cols < cols - 1 and i < len(items) - 1:
            ax = x0 + cell_w - 2
            arrow(d, [(ax - 6, y0 + icon_h // 2), (ax + 2, y0 + icon_h // 2)])
    return im, d


def shapes():
    items = [
        (cut_raw("6.6", (10, 430, 225, 855), 80, wipe=[(143, 560, 225, 700)], lines=[(85, 720, 135, 720)]), "long", "femur"),
        (cut("6.6", (790, 668, 1045, 1115), 80), "short", "cube-like: foot tarsals, like the wrist carpals"),
        (cut("6.6", (135, 40, 248, 412), 80), "flat", "sternum"),
        (cut_raw("6.6", (712, 62, 1090, 455), 76, wipe=[(712, 320, 808, 455), (940, 120, 1090, 150)], lines=[(1000, 145, 940, 215)]), "irregular", "vertebra"),
        (cut_raw("6.6", (140, 965, 310, 1195), 80, wipe=[(272, 1040, 310, 1130)], lines=[(133, 1093, 212, 1093)]), "sesamoid", "patella, in a tendon"),
    ]
    im, d = strip(items, 5, 80, 84, 5, arrows=False, numbered=False)
    return credit(im, d, CC + "fig 6.6, CC BY 4.0")


def growth_hormone():
    grow = lineart("6.19", (92, 98, 190, 462),
                   wipe=[(92, 210, 115, 260)], lines=[(85, 224, 165, 140), (132, 145, 142, 163), (74, 315, 130, 428), (117, 188, 130, 176)])
    done = lineart("6.19", (528, 14, 628, 462),
                   wipe=[(606, 210, 640, 260)], lines=[(650, 199, 546, 44), (594, 52, 577, 90), (650, 255, 586, 428)])
    im, d = canvas(360, 560)
    for x, ic, head, state, name, note in (
            (4, grow, "childhood", "growth plate open", "gigantism",
             "too much GH now: long bones keep lengthening, so very tall"),
            (188, done, "adulthood", "growth plate closed", "acromegaly",
             "too much GH now: no more height; bones of hands, feet and face thicken")):
        d.text((x + 4, 2), head.upper(), font=FONT, fill=EDGE["blue"])
        d.text((x + 4, 10), state.upper(), font=FONT, fill=INK)
        im.paste(ic, (x + (168 - ic.width) // 2, 24 + 455 - ic.height))
        d.text((x + 4, 499), name.upper(), font=FONT, fill=EDGE["red"])
        for i, l in enumerate(_wrap_all(note, 160)):
            d.text((x + 4, 510 + 7 * i), l, font=FONT, fill=GREY)
    d.line((4, 491, 355, 491), fill=INK)
    arrow(d, [(150, 491), (210, 491)])
    return credit(im, d, CC + "fig 6.19, CC BY 4.0 (growth facts: section 6.6)")


def ossification():
    f = "6.17"
    o = {"line_thresh": 60, "dark_v": 0.22}
    items = [
        (cut(f, (22, 78, 108, 340), 62, **o), "cartilage model", "hyaline cartilage"),
        (cut(f, (270, 28, 386, 340), 74, **o), "matrix calcifies", "in the shaft"),
        (cut(f, (486, 92, 610, 434), 80, **o), "primary center", "bone forms in the shaft"),
        (cut(f, (772, 875, 956, 1295), 118, **o), "secondary center", "bone forms in the end"),
        (cut(f, (408, 938, 630, 1420), 128, **o), "growth plate", "cartilage left between end and shaft"),
    ]
    im, d = strip(items, 5, 88, 130, 6)
    return credit(im, d, CC + "fig 6.17, CC BY 4.0")


def fractures():
    items = [(lineart("6.20", box), name, note) for box, name, note in (
        ((438, 150, 498, 254), "transverse", "straight across"),
        ((620, 838, 694, 942), "oblique", "at an angle"),
        ((616, 138, 686, 242), "spiral", "twists around the shaft"),
        ((30, 838, 100, 942), "comminuted", "several pieces"),
        ((234, 832, 302, 936), "impacted", "one end driven into the other"),
        ((424, 838, 494, 942), "greenstick", "only partly broken"))]
    im, d = strip(items, 3, 112, 106, 3, arrows=False, numbered=False)
    return credit(im, d, CC + "fig 6.20, CC BY 4.0")


def repair():
    lines = [(217, 47, 182, 139), (361, 49, 354, 150), (361, 49, 375, 145), (417, 81, 391, 124),
             (291, 236, 356, 169), (412, 272, 387, 147), (575, 279, 540, 178), (694, 81, 739, 166)]
    wipe = [(0, 0, 902, 66), (0, 275, 902, 356), (0, 0, 80, 356), (215, 215, 281, 275),
            (418, 66, 480, 120), (330, 270, 470, 356), (610, 66, 688, 115)]
    items = [(cut_raw("6.21", box, 118, lines=lines, wipe=wipe, line_thresh=70, dark_v=0.2), name, note) for box, name, note in (
        ((84, 66, 214, 275), "fracture hematoma", "clot fills the break"),
        ((282, 66, 414, 275), "internal and external callus", "soft callus bridges it"),
        ((494, 66, 612, 275), "bony callus", "spongy bone"),
        ((688, 66, 808, 275), "remodeled bone", "healed"))]
    im, d = strip(items, 4, 96, 114, 6)
    return credit(im, d, CC + "fig 6.21, CC BY 4.0")


BUILDERS = {"ch6-cls-p2": shapes, "ch6-ex-p1": growth_hormone, "ch6-form-p1": ossification,
            "ch6-frac-p1": fractures, "ch6-frac-p2": repair}
