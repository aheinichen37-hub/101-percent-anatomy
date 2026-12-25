"""Batch 14 reading pictures: circulation, fetal circulation, lymph, immunity, airway, alveoli.
Anatomy is cut from OpenStax A&P 2e figures (keep.json hand fixes); the graphs and the antibody
class icons are drawn here. Facts follow OpenStax A&P 2e chapters 20 to 22."""
import os, sys
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_concept import canvas, FONT, INK, GREY, EDGE, arrow, px
from batch_11 import soft, text, point, finish, CC, BASED


def paste(im, fig, crop, width, at):
    """Pastes a cut of a figure and returns the mapping from figure px to picture px."""
    art = soft(fig, crop, width)
    im.paste(art, at)
    k = width / (crop[2] - crop[0])
    return lambda x, y: (at[0] + round((x - crop[0]) * k), at[1] + round((y - crop[1]) * k))


def labels(d, to, side, x, rows, width=96):
    """rows: (name, y, figure spot...). Names in a column at x, a leader to each spot."""
    for name, y, *spots in rows:
        text(d, (x, y), name, INK, width)
        for p in spots:
            end = (x + width + 2, y + 2) if side == "left" else (x - 2, y + 2)
            point(d, end, to(*p))


def double_loop():
    im, d = canvas(440, 420)
    to = paste(im, "20.2", [255, 20, 540, 645], 180, (130, 6))
    labels(d, to, "left", 4, [("lungs", 30, (345, 75)), ("pulmonary artery (oxygen-poor)", 66, (312, 128)),
                              ("right side of the heart", 118, (361, 222)), ("venae cavae", 190, (278, 300))])
    labels(d, to, "right", 340, [("pulmonary veins (oxygen-rich)", 62, (441, 125)), ("left side of the heart", 118, (392, 222)),
                                 ("aorta", 170, (505, 196)), ("body capillaries", 250, (420, 385))])
    text(d, (340, 24), "pulmonary circuit", EDGE["blue"], 96)
    text(d, (340, 330), "systemic circuit", EDGE["red"], 96)
    text(d, (4, 322), "blue: oxygen-poor blood", EDGE["blue"], 110)
    text(d, (4, 344), "red: oxygen-rich blood", EDGE["red"], 110)
    return finish(im, d, 404, CC + "fig 20.2, CC BY 4.0")


def fetal():
    im, d = canvas(440, 300)
    to = paste(im, "20.44", [250, 380, 720, 820], 240, (100, 6))
    labels(d, to, "left", 4, [("ductus arteriosus", 30, (444, 449)), ("foramen ovale", 58, (428, 488)),
                              ("ductus venosus", 112, (385, 594)), ("inferior vena cava", 148, (413, 590))], 86)
    labels(d, to, "right", 350, [("placenta", 80, (690, 520)), ("umbilical arteries (to placenta)", 168, (598, 662)),
                                 ("umbilical vein (from placenta)", 204, (560, 689))], 86)
    return finish(im, d, 236, CC + "fig 20.44, CC BY 4.0")


def lymph_body():
    im, d = canvas(440, 320)
    to = paste(im, "21.4", [230, 135, 575, 640], 200, (120, 2))
    for a, b in (((228, 135), (356, 234)), ((447, 135), (576, 234)), ((228, 135), (300, 262)), ((520, 135), (576, 262))):   # the inset panels and their arrows
        d.rectangle(to(*a) + to(*b), fill=px.BG)
    labels(d, to, "left", 4, [("right lymphatic duct (into right neck veins)", 40, (384, 264)),
                              ("shaded area: drained by right lymphatic duct", 110, (322, 370)),
                              ("lymph nodes", 180, (332, 338))], 104)
    labels(d, to, "right", 336, [("thoracic duct", 74, (402, 345)), ("cisterna chyli (start of thoracic duct)", 126, (399, 400)),
                                 ("lymphatic vessels", 210, (512, 440))], 100)
    text(d, (336, 250), "the thoracic duct drains the rest of the body", GREY, 100)
    return finish(im, d, 298, CC + "fig 21.4, CC BY 4.0")


def node_spleen():
    im, d = canvas(440, 430)
    text(d, (220, 6), "lymph node in section", EDGE["green"], 200, True)
    to = paste(im, "21.8", [590, 72, 862, 302], 200, (120, 16))
    labels(d, to, "left", 4, [("germinal center", 60, (640, 158)), ("cortex", 100, (628, 215))], 80)
    labels(d, to, "right", 356, [("capsule", 40, (778, 105))], 80)
    # lymph flows in through the afferent vessels and out through the efferent ones
    text(d, (356, 14), "lymph out", INK, 80)
    a, b = to(748, 88), (352, 18)
    arrow(d, [a, (a[0], b[1]), b])
    text(d, (356, 164), "lymph in", INK, 80)
    a, b = to(752, 290), (352, 168)
    arrow(d, [b, (a[0] + 14, b[1]), a])
    top = 200
    text(d, (220, top), "spleen in section (close up)", EDGE["red"], 220, True)
    to = paste(im, "21.9", [547, 75, 912, 348], 240, (100, top + 12))
    labels(d, to, "left", 4, [("red pulp: removes old red cells", top + 30, (575, 180)),
                              ("white pulp: lymphocytes", top + 100, (630, 258))], 88)
    labels(d, to, "right", 356, [("trabecula", top + 26, (735, 84)), ("arteriole", top + 100, (778, 232)),
                                 ("venule", top + 140, (868, 300))], 80)
    return finish(im, d, top + 12 + 180, CC + "figs 21.8 and 21.9, CC BY 4.0")


def mhc():
    im, d = canvas(440, 290)
    text(d, (4, 8), "every nucleated cell: MHC class I", EDGE["red"], 420)
    to = paste(im, "21.20", [120, 565, 358, 668], 220, (110, 18))
    labels(d, to, "left", 4, [("infected body cell", 50, (150, 602))], 88)
    labels(d, to, "right", 348, [("cytotoxic T cell", 40, (318, 596))], 88)
    for name, x, spot in [("MHC class I", 132, (224, 620)), ("antigen", 226, (238, 617))]:
        text(d, (x, 126), name, INK, 90)
        point(d, (x + 24, 122), to(*spot))
    text(d, (4, 148), "antigen-presenting cells: MHC class II", EDGE["blue"], 420)
    to = paste(im, "21.20", [125, 272, 408, 376], 260, (90, 160))
    labels(d, to, "left", 4, [("dendritic cell (its tip, close up)", 192, (170, 336))], 78)
    labels(d, to, "right", 364, [("helper T cell", 188, (368, 322))], 72)
    for name, x, spot in [("MHC class II", 160, (260, 328)), ("antigen", 262, (270, 328))]:
        text(d, (x, 266), name, INK, 90)
        point(d, (x + 24, 262), to(*spot))
    return finish(im, d, 274, CC + "fig 21.20, CC BY 4.0")


def _y(d, x, y, s=1, colour=None):
    """A small pixel antibody with its stem's foot at (x, y)."""
    c = colour or EDGE["blue"]
    for pts in ([(x, y), (x, y - 7 * s)], [(x, y - 7 * s), (x - 6 * s, y - 13 * s)], [(x, y - 7 * s), (x + 6 * s, y - 13 * s)]):
        d.line(pts, fill=c, width=2)


def antibody():
    im, d = canvas(440, 290)
    big = soft("21.21", [44, 58, 292, 314], 170)
    im.paste(big, (100, 8))
    k = 170 / 248
    to = lambda x, y: (100 + round((x - 44) * k), 8 + round((y - 58) * k))
    text(d, (4, 24), "variable region (arm tips): binds the antigen", INK, 88)
    point(d, (94, 28), to(72, 100))
    text(d, (318, 24), "variable region", INK, 100)
    point(d, (316, 28), to(262, 100))
    text(d, (318, 140), "constant region (stem): sets the class", INK, 110)
    point(d, (316, 144), to(188, 266))
    top = 196
    for i, (name, note) in enumerate([("IgG", "most common in blood"), ("IgM", "five units"), ("IgA", "two units when secreted"),
                                      ("IgE", "allergy, parasites"), ("IgD", "on B cells")]):
        cx = 44 + i * 88
        if name == "IgM":                  # five Y units, stems to the middle, arms outward
            unit = Image.new("RGBA", (15, 15))
            from PIL import ImageDraw
            _y(ImageDraw.Draw(unit), 7, 14)
            for n in range(5):
                import math
                a = math.radians(72 * n)
                r = unit.rotate(-72 * n, resample=Image.NEAREST)
                im.paste(r, (cx - 7 + round(12 * math.sin(a)), top + 16 - round(12 * math.cos(a))), r)
        elif name == "IgA":                # two units joined stem to stem
            unit = Image.new("RGBA", (15, 15))
            from PIL import ImageDraw
            _y(ImageDraw.Draw(unit), 7, 14)
            for angle, dx in ((90, -14), (-90, 0)):
                r = unit.rotate(angle, resample=Image.NEAREST)
                im.paste(r, (cx + dx, top + 9), r)
        else:
            _y(d, cx, top + 26)
        text(d, (cx, top + 44), name, INK, 40, True)
        text(d, (cx, top + 54), note, GREY, 84, True)
    return finish(im, d, top + 72, CC + "fig 21.21, CC BY 4.0; class icons drawn after section 21.4")


def _axes(d, x0, y0, x1, y1, ylabel, xlabel):
    d.line((x0, y0, x0, y1), fill=INK)
    d.line((x0, y1, x1, y1), fill=INK)
    text(d, (x0 + 4, y0 - 8), ylabel, GREY, 200)
    text(d, ((x0 + x1) // 2, y1 + 8), xlabel, GREY, 200, True)


def _smooth(pts):
    """Points joined by half-cosine steps, so peaks and troughs are flat on top."""
    import math
    out = []
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        for x in range(ax, bx):
            t = (x - ax) / (bx - ax)
            out.append((x, round(ay + (by - ay) * (1 - math.cos(math.pi * t)) / 2)))
    return out + [pts[-1]]


def response():
    im, d = canvas(400, 220)
    _axes(d, 30, 16, 390, 190, "antibody level", "time (weeks)")
    first, second = 48, 210
    d.line(_smooth([(first, 188), (130, 144), (second, 172), (290, 34), (385, 116)]), fill=EDGE["red"], width=2)
    for x, name in ((first, "first exposure"), (second, "second exposure")):
        arrow(d, [(x, 196), (x, 191)])
        for y in range(40, 190, 6):
            d.line((x, y, x, y + 2), fill=GREY)
        text(d, (x + 4, 36), name, INK, 70)
    text(d, (130, 116), "primary response: slow and small", EDGE["red"], 80, True)
    text(d, (342, 146), "secondary response: fast and large", EDGE["red"], 80, True)
    return finish(im, d, 206, BASED + "fig 21.24")


def hiv():
    im, d = canvas(420, 240)
    cell = soft("21.20", [292, 278, 408, 374], 80)
    im.paste(cell, (20, 40))
    for vx, vy in ((14, 34), (100, 30), (108, 92), (30, 122)):      # virus particles on and near the cell
        d.ellipse((vx - 4, vy - 4, vx + 4, vy + 4), fill=EDGE["purple"])
        for dx, dy in ((0, -7), (0, 7), (-7, 0), (7, 0), (5, 5), (-5, -5), (5, -5), (-5, 5)):
            d.line((vx + dx * 4 // 7, vy + dy * 4 // 7, vx + dx, vy + dy), fill=EDGE["purple"])
    text(d, (62, 8), "HIV attacks helper T cells", INK, 130, True)
    text(d, (62, 140), "purple: virus particles (not to scale)", GREY, 110, True)
    x0, y0, x1, y1 = 140, 30, 410, 200
    _axes(d, x0, y0, x1, y1, "helper T cell count", "years without treatment")
    line = 160
    for x in range(x0, x1, 8):
        d.line((x, line, x + 3, line), fill=EDGE["red"])
    d.line(_smooth([(x0 + 4, 48), (x0 + 60, 96), (x0 + 120, 104), (x1 - 8, 192)]), fill=EDGE["blue"], width=2)
    text(d, (x0 + 6, line + 6), "AIDS: under 200 cells per microliter", EDGE["red"], 190)
    return finish(im, d, 218, CC + "fig 21.20 (cell), CC BY 4.0; graph drawn after section 21.7")


def airway():
    im, d = canvas(440, 330)
    to = paste(im, "22.4", [215, 30, 640, 558], 240, (100, 4))
    labels(d, to, "left", 4, [("nasopharynx", 110, (312, 236)), ("oropharynx", 180, (298, 372)),
                              ("laryngopharynx", 214, (306, 436)), ("vocal folds", 250, (362, 478)),
                              ("trachea", 292, (345, 550))], 88)
    labels(d, to, "right", 350, [("nasal cavity", 44, (500, 165)), ("nasal conchae", 84, (445, 145), (452, 174)),
                                 ("epiglottis", 190, (340, 385)), ("larynx (voice box)", 256, (397, 478))], 86)
    return finish(im, d, 310, CC + "fig 22.4, CC BY 4.0")


def alveoli():
    im, d = canvas(440, 420)
    text(d, (220, 6), "cluster of alveoli wrapped in capillaries", EDGE["red"], 260, True)
    paste(im, "22.11", [35, 25, 232, 222], 170, (135, 16))
    top = 196
    text(d, (220, top), "one alveolus cut open", EDGE["purple"], 200, True)
    to = paste(im, "22.11", [10, 307, 225, 522], 200, (120, top + 10))
    labels(d, to, "left", 4, [("alveolar macrophage", top + 80, (86, 402)), ("type II cell (makes surfactant)", top + 188, (122, 507))], 100)
    labels(d, to, "right", 340, [("capillary", top + 40, (190, 376)), ("respiratory membrane: alveolar wall plus capillary wall", top + 80, (204, 396)),
                                 ("type I cell (gas exchange)", top + 140, (210, 440))], 96)
    return finish(im, d, top + 212, CC + "fig 22.11, CC BY 4.0")


BUILDERS = {"ch20-vein-p1": double_loop, "ch20-vein-p2": fetal, "ch21-lym-p1": lymph_body, "ch21-lym-p2": node_spleen,
            "ch21-tc-p1": mhc, "ch21-ab-p1": antibody, "ch21-ab-p2": response, "ch21-dis-p1": hiv,
            "ch22-anat-p1": airway, "ch22-anat-p2": alveoli}
