import os, sys
import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_concept import canvas, credit, FONT, INK, GREY, EDGE, px
from batch_11 import soft, text, point, finish, CC, BASED

HEART = [228, 20, 640, 515]


def wbc():
    cells = [("neutrophil", "lobed nucleus", "18.11", (20, 15, 182, 195), 66),
             ("eosinophil", "red granules", "18.11", (240, 15, 442, 190), 72),
             ("basophil", "dark granules", "18.11", (505, 15, 700, 190), 70),
             ("lymphocyte", "big round nucleus", "18.4", (938, 553, 990, 598), 56),
             ("monocyte", "kidney-shaped nucleus", "18.4", (594, 645, 650, 697), 74)]
    im, d = canvas(420, 130)
    for i, (name, note, fig, crop, w) in enumerate(cells):
        x = 2 + i * 83
        src = Image.open(os.path.join(os.path.dirname(__file__), "../../../figs", fig + ".jpg")).convert("RGB").crop(crop)
        src = src.resize((w, round(src.height * w / src.width)), Image.LANCZOS)
        a = np.array(src.quantize(20, kmeans=3, dither=Image.NONE).convert("RGB"))
        a[a.min(-1) > 238] = px.BG
        im.paste(Image.fromarray(a), (x + (82 - w) // 2, 46 - src.height // 2))
        text(d, (x + 41, 92), name, INK, 82, True)
        text(d, (x + 41, 104), note, GREY, 74, True)
    return finish(im, d, 118, CC + "figs 18.11 and 18.4, CC BY 4.0")


def heart_open():
    w = 210
    art = soft("19.9", HEART, w)
    flow = soft("19.4", [488, 28, 822, 432], 170)
    im, d = canvas(440, 520)
    ox, oy = 115, 4
    im.paste(art, (ox, oy))
    at = lambda fx, fy: (ox + round((fx - HEART[0]) * w / 412), oy + round((fy - HEART[1]) * w / 412))
    left = [("aorta", 14, (385, 80)), ("superior vena cava", 36, (318, 96)), ("pulmonary trunk", 70, (448, 172)),
            ("right atrium", 100, (300, 265)), ("tricuspid valve", 140, (340, 347)), ("chordae tendineae", 172, (375, 398)),
            ("right ventricle", 204, (335, 385)), ("inferior vena cava", 236, (326, 478))]
    right = [("left atrium", 68, (515, 210)), ("mitral valve", 110, (522, 280)), ("aortic valve", 134, (465, 282)),
             ("pulmonary valve", 158, (422, 272)), ("left ventricle", 184, (550, 350)), ("papillary muscle", 208, (527, 392)),
             ("interventricular septum", 236, (495, 430))]
    for s, y, p in left:
        text(d, (4, y), s, INK, 94)
        point(d, (100, y + 2), at(*p))
    for s, y, p in right:
        text(d, (342, y), s, INK, 96)
        point(d, (340, y + 2), at(*p))
    top = oy + art.height + 14
    text(d, (220, top), "blood flow (white arrows)", EDGE["blue"], 300, True)
    im.paste(flow, (135, top + 10))
    text(d, (4, top + 70), "oxygen-poor blood (blue): venae cavae, right heart, pulmonary trunk, lungs", EDGE["blue"], 120)
    text(d, (318, top + 70), "oxygen-rich blood (red): lungs, left heart, aorta, body", EDGE["red"], 118)
    return finish(im, d, top + 10 + flow.height, CC + "figs 19.9 and 19.4, CC BY 4.0")


def conduction():
    crop = [305, 75, 690, 560]
    w = 220
    art = soft("19.18", crop, w)
    im, d = canvas(430, 310)
    ox, oy = 104, 4
    im.paste(art, (ox, oy))
    at = lambda fx, fy: (ox + round((fx - crop[0]) * w / 385), oy + round((fy - crop[1]) * w / 385))
    for s, y, p in (("1 SA node (sinoatrial)", 96, (397, 259)), ("2 AV node (atrioventricular)", 154, (419, 326))):
        text(d, (4, y), s, INK, 96)
        point(d, (103, y + 2), at(*p))
    for s, y, p in (("3 AV bundle (bundle of His)", 116, (468, 349)), ("4 right and left bundle branches", 172, (531, 434)),
                    ("5 Purkinje fibers", 238, (676, 478))):
        text(d, (328, y), s, INK, 100)
        point(d, (326, y + 2), at(*p))
    return finish(im, d, oy + art.height, CC + "fig 19.18, CC BY 4.0")


ATRIA = [[(266, 265), (275, 225), (305, 210), (345, 215), (375, 245), (368, 300), (340, 330), (295, 330), (270, 305)],
         [(478, 215), (495, 178), (530, 172), (562, 190), (572, 225), (555, 258), (515, 262), (485, 245)]]
VENTRICLES = [[(335, 345), (380, 330), (446, 290), (470, 300), (520, 300), (580, 285), (620, 340), (625, 450), (590, 505),
               (520, 505), (440, 495), (390, 470), (345, 420)]]


def ecg():
    im, d = canvas(420, 320)
    W = 400
    base = 92
    mv = 70                                  # art px per millivolt
    sx = lambda t: 14 + round(t * 490)       # art px per second

    def v(t):
        for a, b, amp in ((0.08, 0.17, 0.15), (0.44, 0.62, 0.30)):     # P and T waves
            if a <= t <= b:
                return amp * np.sin(np.pi * (t - a) / (b - a))
        return float(np.interp(t, [0, 0.23, 0.25, 0.275, 0.30, 0.32, 0.8], [0, 0, -0.1, 1.0, -0.22, 0, 0]))
    for x in range(10, 411, 20):
        d.line((x, 8, x, 116), fill=(0xec, 0xda, 0xd4))
    for y in range(8, 117, 18):
        d.line((10, y, 410, y), fill=(0xec, 0xda, 0xd4))
    pts = [(sx(t), round(base - mv * v(t))) for t in np.arange(0, 0.8001, 0.0025)]
    d.line(pts, fill=INK)
    for s, x, y in (("P", sx(0.125), base - 24), ("QRS complex", sx(0.34) + 20, 20), ("T", sx(0.53), base - 34)):
        text(d, (x, y), s, EDGE["red"], 90, True)
    crop = HEART
    w = 100
    for i, (name, note, region, wave) in enumerate((
            ("P wave", "atria depolarize, then contract", ATRIA, 0.125),
            ("QRS complex", "ventricles depolarize, then contract (atria repolarize, hidden)", VENTRICLES, 0.275),
            ("T wave", "ventricles repolarize, then relax", VENTRICLES, 0.53))):
        art = soft("19.9", crop, w).convert("RGBA")
        over = Image.new("RGBA", art.size, (0, 0, 0, 0))
        od = ImageDraw.Draw(over)
        for poly in region:
            od.polygon([((x - crop[0]) * w / 412, (y - crop[1]) * w / 412) for x, y in poly],
                       fill=(0x4f, 0xd4, 0xff, 150), outline=(0x1f, 0x9f, 0xd0, 255))
        art = Image.alpha_composite(art, over).convert("RGB")
        x = 20 + i * 140
        im.paste(art, (x, 134))
        text(d, (x + w // 2, 260), name, EDGE["red"], 120, True)
        text(d, (x + w // 2, 270), note, INK, 120, True)
    return finish(im, d, 298, CC + "fig 19.9, CC BY 4.0; ECG trace after section 19.2")


BUILDERS = {"ch18-wbc-p1": wbc, "ch19-anat-p1": heart_open, "ch19-cond-p1": conduction, "ch19-cond-p2": ecg}
