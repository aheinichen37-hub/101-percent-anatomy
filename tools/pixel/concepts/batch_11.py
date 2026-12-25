import os, sys
import cv2
import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from build_concept import canvas, box, arrow, credit, FONT, INK, GREY, FILL, EDGE, px, _wrap_all
import keep_art

CC = "Adapted from OpenStax Anatomy and Physiology 2e, "
BASED = "Based on OpenStax Anatomy and Physiology 2e, "


def cut(fig, crop, width):
    """A keep-mode cut of a figure, `width` art px wide (specs/keep.json has its hand fixes)."""
    x0, y0, x1, y1 = crop
    size = (width, round((y1 - y0) * width / (x1 - x0)))
    return Image.fromarray(keep_art.art(fig, crop, size, px.OUTLINE, px.BG))


def soft(fig, crop, width):
    """A plain quantized cut (same hand fixes as cut), for fine line art whose small parts
    keep mode's outlines would swallow."""
    x0, y0, x1, y1 = crop
    src = Image.fromarray(keep_art.clean(fig)[y0:y1, x0:x1])
    src = src.resize((width, round((y1 - y0) * width / (x1 - x0))), Image.LANCZOS)
    out = np.array(src.quantize(32, kmeans=3, dither=Image.NONE).convert("RGB"))
    n, cc = cv2.connectedComponents((out.min(-1) > 240).astype(np.uint8), connectivity=4)
    edge = np.unique(np.concatenate([cc[0], cc[-1], cc[:, 0], cc[:, -1]]))
    out[np.isin(cc, edge[edge > 0])] = px.BG
    return Image.fromarray(out)


def text(d, at, s, colour=INK, width=400, centre=False):
    for i, l in enumerate(_wrap_all(s, width)):
        x = at[0] - FONT.getlength(l) // 2 if centre else at[0]
        d.text((x, at[1] + 7 * i - 3), l, font=FONT, fill=colour)


def point(d, start, to):
    d.line((start, to), fill=px.BG, width=3)
    d.line((start, to), fill=INK)
    d.rectangle((to[0] - 1, to[1] - 1, to[0], to[1]), fill=INK)


def chain(d, x, y, w, steps, gap=9):
    """Boxes top to bottom with arrows; returns the bottom edge."""
    for i, (title, body, colour) in enumerate(steps):
        if i:
            arrow(d, [(x + w // 2, y - gap), (x + w // 2, y - 1)])
        y += box(d, x, y, w, title, body, colour) + gap
    return y - gap


def finish(im, d, bottom, note):
    return credit(im.crop((0, 0, im.width, bottom + 6)), d, note)


def receptors():
    im, d = canvas(384, 190)
    cells = [("chemoreceptor", "chemicals: taste, smell, blood chemistry", "green"),
             ("mechanoreceptor", "touch, pressure, vibration, stretch, sound", "blue"),
             ("thermoreceptor", "temperature: warm or cold", "red"),
             ("nociceptor", "pain: tissue damage", "purple"),
             ("photoreceptor", "light: rods and cones", "cream"),
             ("osmoreceptor", "solute concentration of body fluids", "blue")]
    for i, (name, what, c) in enumerate(cells):
        x, y = 4 + (i % 3) * 126, 4 + (i // 3) * 88
        d.rectangle((x, y, x + 121, y + 83), fill=FILL[c], outline=INK)
        cx, cy = x + 61, y + 32
        if i == 0:        # a molecule
            for a, b in (((cx - 12, cy + 6), (cx, cy - 4)), ((cx, cy - 4), (cx + 12, cy + 6))):
                d.line((a, b), fill=INK)
            for px_, py_ in ((cx - 12, cy + 6), (cx, cy - 4), (cx + 12, cy + 6)):
                d.ellipse((px_ - 4, py_ - 4, px_ + 4, py_ + 4), fill=EDGE[c], outline=INK)
        elif i == 1:      # pressure on a surface
            d.line((cx - 18, cy + 6, cx - 7, cy + 6, cx, cy + 11, cx + 7, cy + 6, cx + 18, cy + 6), fill=INK)
            arrow(d, [(cx, cy - 12), (cx, cy + 6)])
        elif i == 2:      # thermometer
            d.rectangle((cx - 2, cy - 13, cx + 2, cy + 5), fill=px.BG, outline=INK)
            d.ellipse((cx - 5, cy + 3, cx + 5, cy + 13), fill=EDGE[c], outline=INK)
            d.line((cx, cy - 4, cx, cy + 6), fill=EDGE[c])
        elif i == 3:      # a sharp point
            d.polygon([(cx, cy + 12), (cx - 3, cy - 2), (cx + 3, cy - 2)], fill=px.BG, outline=INK)
            d.ellipse((cx - 6, cy - 13, cx + 6, cy - 2), fill=EDGE[c], outline=INK)
        elif i == 4:      # sun
            d.ellipse((cx - 6, cy - 6, cx + 6, cy + 6), fill=EDGE[c], outline=INK)
            for dx, dy in ((0, 1), (1, 0), (0, -1), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)):
                k = 9 if dx * dy == 0 else 7
                d.line((cx + dx * k, cy + dy * k, cx + dx * (k + 3), cy + dy * (k + 3)), fill=INK)
        else:             # a drop with dissolved particles
            d.polygon([(cx, cy - 13), (cx - 9, cy + 2), (cx - 7, cy + 9), (cx, cy + 12), (cx + 7, cy + 9), (cx + 9, cy + 2)],
                      fill=px.BG, outline=INK)
            for px_, py_ in ((-3, 0), (3, 4), (-2, 7), (1, -5)):
                d.rectangle((cx + px_, cy + py_, cx + px_ + 1, cy + py_ + 1), fill=EDGE[c])
        text(d, (cx, y + 52), name, EDGE[c], 116, True)
        text(d, (cx, y + 63), what, INK, 112, True)
    return finish(im, d, 176, BASED + "section 14.1")


def divisions():
    im, d = canvas(384, 300)
    a = chain(d, 6, 4, 180, [
        ("sympathetic", "starts in the thoracolumbar spinal cord (T1 to L2)", "red"),
        ("short preganglionic fiber", "", "plain"),
        ("chain ganglion", "close to the spinal cord", "cream"),
        ("long postganglionic fiber", "", "plain"),
        ("target organ", "fight or flight", "red")], 11)
    b = chain(d, 198, 4, 180, [
        ("parasympathetic", "starts in the brainstem or the sacral spinal cord", "blue"),
        ("long preganglionic fiber", "", "plain"),
        ("terminal ganglion", "at or in the target organ", "cream"),
        ("short postganglionic fiber", "", "plain"),
        ("target organ", "rest and digest", "blue")], 11)
    return finish(im, d, max(a, b), BASED + "sections 15.1 and 15.2")


def transmitters():
    im, d = canvas(400, 220)
    cols = [4, 108, 252]
    text(d, (cols[0], 8), "pathway", GREY)
    text(d, (cols[1], 8), "at the ganglion", GREY)
    text(d, (cols[2], 8), "at the target organ", GREY)
    y = 18
    for name, c, ganglion, target in (
            ("parasympathetic", "blue", "ACh on nicotinic receptors", "ACh on muscarinic receptors"),
            ("sympathetic", "red", "ACh on nicotinic receptors", "norepinephrine on alpha and beta receptors"),
            ("sympathetic to sweat glands (exception)", "purple", "ACh on nicotinic receptors", "ACh on muscarinic receptors")):
        hs = [box(d, cols[0], y, 92, "", name, c)]
        hs.append(box(d, cols[1], y, 132, "preganglionic neuron", ganglion, "cream"))
        hs.append(box(d, cols[2], y, 144, "postganglionic neuron", target, c))
        for x in (cols[1], cols[2]):
            arrow(d, [(x - 12, y + 10), (x - 1, y + 10)])
        y += max(hs) + 8
    return finish(im, d, y - 8, BASED + "section 15.2")


def baroreflex():
    im, d = canvas(384, 230)
    bw = 150
    pts = {1: (117, 4), 2: (228, 58), 3: (228, 122), 4: (117, 180), 5: (6, 122), 6: (6, 58)}
    steps = {1: ("1 stimulus", "blood pressure rises", "red"),
             2: ("2 baroreceptors", "in the carotid arteries and aorta are stretched", "cream"),
             3: ("3 medulla", "cardiovascular center receives the signal", "purple"),
             4: ("4 autonomic output", "more parasympathetic, less sympathetic", "blue"),
             5: ("5 heart and vessels", "heart slows; vessels widen", "blue"),
             6: ("6 response", "blood pressure falls back to normal", "green")}
    h = {k: box(d, *pts[k], bw, *steps[k]) for k in pts}
    mid = lambda k: pts[k][0] + bw // 2
    arrow(d, [(pts[1][0] + bw, 14), (mid(2), 14), (mid(2), pts[2][1] - 1)])
    arrow(d, [(mid(2), pts[2][1] + h[2]), (mid(3), pts[3][1] - 1)])
    y4 = pts[4][1] + 10
    arrow(d, [(mid(3), pts[3][1] + h[3]), (mid(3), y4), (pts[4][0] + bw + 1, y4)])
    arrow(d, [(pts[4][0] - 1, y4), (mid(5), y4), (mid(5), pts[5][1] + h[5] + 1)])
    arrow(d, [(mid(5), pts[5][1]), (mid(6), pts[6][1] + h[6] + 1)])
    arrow(d, [(mid(6), pts[6][1]), (mid(6), 14), (pts[1][0] - 1, 14)])
    text(d, (192, 96), "negative feedback", EDGE["red"], 100, True)
    return finish(im, d, pts[4][1] + h[4], BASED + "section 15.3 and 20.4")


def hormones():
    im, d = canvas(384, 320)
    a = chain(d, 6, 4, 180, [
        ("steroid hormone", "lipid-soluble; travels on a transport protein", "cream"),
        ("crosses the membrane", "diffuses straight through", "plain"),
        ("intracellular receptor", "forms a hormone-receptor complex", "blue"),
        ("acts on DNA", "in the nucleus; turns genes on or off", "purple"),
        ("new proteins", "change what the cell does (slower)", "green")])
    b = chain(d, 198, 4, 180, [
        ("peptide hormone", "water-soluble; cannot cross the membrane", "cream"),
        ("surface receptor", "binds on the outside of the cell", "blue"),
        ("G protein", "activated inside the membrane", "red"),
        ("adenylyl cyclase", "turns ATP into cAMP", "plain"),
        ("cAMP", "the second messenger", "purple"),
        ("protein kinases", "activate proteins in the cytoplasm (faster)", "green")])
    return finish(im, d, max(a, b), BASED + "section 17.2, figs 17.4 and 17.5")


def glucose():
    im, d = canvas(384, 280)
    text(d, (192, 8), "normal blood glucose", EDGE["green"], 300, True)
    a = chain(d, 6, 36, 180, [
        ("after a meal", "blood glucose rises", "red"),
        ("beta cells", "of the pancreatic islets release insulin", "blue"),
        ("cells take in glucose", "liver stores it as glycogen", "cream"),
        ("result", "blood glucose falls back to normal", "green")])
    b = chain(d, 198, 36, 180, [
        ("between meals", "blood glucose falls", "red"),
        ("alpha cells", "of the pancreatic islets release glucagon", "purple"),
        ("liver releases glucose", "breaks down glycogen and makes new glucose", "cream"),
        ("result", "blood glucose rises back to normal", "green")])
    arrow(d, [(130, 8), (96, 8), (96, 35)])
    arrow(d, [(254, 8), (288, 8), (288, 35)])
    return finish(im, d, max(a, b), BASED + "section 17.9")


def pituitary():
    post = soft("17.8", [478, 262, 795, 732], 150)
    ant = soft("17.9", [272, 300, 502, 746], 108)
    im, d = canvas(440, 340)
    im.paste(post, (6, 22))
    im.paste(ant, (264, 22))
    text(d, (100, 8), "posterior pituitary", EDGE["blue"], 190, True)
    text(d, (340, 8), "anterior pituitary", EDGE["red"], 180, True)
    at = lambda fx, fy: (6 + round((fx - 478) * 150 / 317), 22 + round((fy - 262) * 150 / 317))
    bt = lambda fx, fy: (264 + round((fx - 272) * 108 / 230), 22 + round((fy - 300) * 108 / 230))
    for s, y, to in (("hypothalamus", 40, at(735, 345)), ("infundibulum", 100, at(597, 500)),
                     ("neurons from the hypothalamus", 138, at(588, 565)), ("posterior pituitary", 196, at(660, 650))):
        text(d, (170, y), s, INK, 76)
        point(d, (168, y + 2), to)
    for s, y, to in (("hypophyseal portal system", 120, bt(372, 525)), ("anterior pituitary", 180, bt(300, 670))):
        text(d, (374, y), s, INK, 62)
        point(d, (372, y + 2), to)
    y = 22 + max(post.height, ant.height) + 8
    box(d, 6, y, 206, "releases into the blood", "ADH to the kidneys; oxytocin to the uterus and breasts", "blue")
    h = box(d, 228, y, 206, "releases into the blood",
            "GH to most tissues; TSH to the thyroid; ACTH to the adrenal cortex; FSH and LH to the gonads; prolactin to the breasts", "red")
    return finish(im, d, y + h, CC + "figs 17.8 and 17.9, CC BY 4.0")


def thyroid():
    back = soft("17.12", [180, 455, 500, 808], 160)
    raw = np.array(Image.open(os.path.join(keep_art.REPO, "figs/17.12.jpg")).convert("RGB"))
    lead = np.zeros(raw.shape[:2], np.uint8)          # the textbook's three leader lines
    for a, b in (((405, 1098), (530, 1066)), ((373, 1132), (530, 1132)), ((330, 1170), (530, 1219))):
        cv2.line(lead, a, b, 255, 4)
    micro = Image.fromarray(cv2.inpaint(raw, lead, 3, cv2.INPAINT_TELEA)).crop((22, 922, 506, 1286))
    micro = micro.resize((200, 150), Image.LANCZOS)
    im, d = canvas(420, 260)
    text(d, (90, 8), "from behind", EDGE["blue"], 170, True)
    text(d, (310, 8), "close-up (real micrograph)", EDGE["blue"], 200, True)
    im.paste(back, (4, 18))
    im.paste(micro, (212, 18))
    d.rectangle((211, 17, 412, 168), outline=INK)
    at = lambda fx, fy: (4 + round((fx - 180) * 160 / 320), 18 + round((fy - 455) * 160 / 320))
    m = lambda fx, fy: (212 + round((fx - 22) * 200 / 484), 18 + round((fy - 922) * 150 / 364))
    y = 18 + back.height + 10
    text(d, (4, y), "parathyroid glands (4)", INK, 110)
    point(d, (40, y - 5), at(291, 725))
    text(d, (124, y), "thyroid gland", INK, 70)
    point(d, (140, y - 5), at(408, 752))
    text(d, (92, y + 24), "trachea", INK, 60)
    point(d, (100, y + 19), at(348, 790))
    for s, x, y, to in (("parafollicular cell", 338, 204, m(405, 1098)), ("colloid in a follicle", 280, 180, m(372, 1132)),
                        ("follicle cells", 214, 204, m(330, 1170))):
        text(d, (x, y), s, INK, 66)
        point(d, (x + 20, y - 5), to)
    return finish(im, d, y + 36, CC + "fig 17.12, CC BY 4.0")


def adrenal():
    gland = soft("17.17", [22, 95, 250, 270], 160)
    im, d = canvas(420, 250)
    im.paste(gland, (4, 40))
    at = lambda fx, fy: (4 + round((fx - 22) * 160 / 228), 40 + round((fy - 95) * 160 / 228))
    text(d, (4, 14), "adrenal gland", EDGE["blue"], 160)
    text(d, (4, 24), "on top of the kidney", GREY, 160)
    text(d, (4, 180), "kidney", INK, 60)
    point(d, (20, 175), at(140, 250))
    y = 4
    zones = [("zona glomerulosa (cortex)", "aldosterone (a mineralocorticoid)", "cream"),
             ("zona fasciculata (cortex)", "cortisol (a glucocorticoid)", "cream"),
             ("zona reticularis (cortex)", "androgens (sex hormones)", "cream"),
             ("medulla", "epinephrine and norepinephrine", "red")]
    text(d, (216, 8), "outside", GREY)
    y = 16
    for t, b, c in zones:
        y += box(d, 216, y, 198, t, b, c) + 2
    text(d, (216, y + 6), "center", GREY)
    point(d, (164, 30), at(98, 168))
    d.line((164, 30, 215, 30), fill=INK)
    point(d, (188, 150), at(143, 184))
    d.line((188, 150, 215, 150), fill=INK)
    text(d, (130, 18), "cortex", INK, 40)
    text(d, (176, 155), "medulla", INK, 40)
    return finish(im, d, 190, CC + "fig 17.17, CC BY 4.0")


def tube():
    t = cut("18.2", [226, 18, 294, 376], 46)
    im, d = canvas(300, 260)
    im.paste(t, (120, 6))
    at = lambda fx, fy: (120 + round((fx - 226) * 46 / 68), 6 + round((fy - 18) * 46 / 68))
    for s, y, to in (("plasma (about 55%)", 90, at(252, 165)), ("buffy coat: white blood cells and platelets (under 1%)", 140, at(252, 237)),
                     ("red blood cells (about 45%)", 190, at(252, 305))):
        text(d, (184, y), s, INK, 110)
        point(d, (182, y + 2), to)
    a, b = at(252, 244)[1], at(252, 362)[1]
    d.line((112, a, 108, a, 108, b, 112, b), fill=INK)
    text(d, (6, (a + b) // 2 - 12), "hematocrit: the red cell share of blood volume", INK, 96)
    d.line((96, (a + b) // 2, 108, (a + b) // 2), fill=INK)
    return finish(im, d, 6 + t.height, CC + "fig 18.2, CC BY 4.0")


def family():
    im, d = canvas(420, 260)
    box(d, 130, 4, 160, "", "hemopoietic stem cell", "purple")
    box(d, 70, 44, 110, "", "myeloid stem cell", "red")
    box(d, 300, 44, 112, "", "lymphoid stem cell", "blue")
    arrow(d, [(210, 20), (210, 30), (125, 30), (125, 43)])
    arrow(d, [(210, 30), (356, 30), (356, 43)])
    d.line((125, 60, 125, 74), fill=INK)
    d.line((60, 74, 60, 200), fill=INK)
    d.line((60, 74, 125, 74), fill=INK)
    y = 84
    for name, note in (("red blood cells", "carry oxygen"), ("platelets", "from megakaryocytes"),
                       ("neutrophils", ""), ("eosinophils", ""), ("basophils", ""), ("monocytes", "")):
        h = box(d, 80, y, 130, name, note, "red")
        arrow(d, [(60, y + 7), (79, y + 7)])
        d.line((60, 200, 60, y + 7), fill=INK)
        y += h + 3
    arrow(d, [(356, 60), (356, 83)])
    box(d, 300, 84, 112, "lymphocytes", "B cells, T cells and natural killer cells", "blue")
    return finish(im, d, y, BASED + "section 18.2, fig 18.4")


def rbc():
    cells = Image.open(os.path.join(keep_art.REPO, "figs/18.5.jpg")).convert("RGB")
    def cell(c, w):
        s = cells.crop(c)
        s = s.resize((w, round(s.height * w / s.width)), Image.LANCZOS)
        return s.quantize(10, dither=Image.NONE).convert("RGB")
    face, side = cell((20, 180, 124, 296), 70), cell((164, 222, 250, 322), 60)
    hb = cut("18.7", [88, 124, 428, 436], 180)
    im, d = canvas(420, 250)
    text(d, (90, 8), "red blood cells (photo)", EDGE["red"], 170, True)
    im.paste(face, (12, 22))
    im.paste(side, (100, 30))
    text(d, (47, 110), "face view: pale dimple", INK, 80, True)
    text(d, (130, 110), "tilted: disc dented on both sides", INK, 76, True)
    text(d, (90, 146), "shape: biconcave disc, no nucleus", GREY, 150, True)
    text(d, (320, 8), "hemoglobin", EDGE["red"], 170, True)
    im.paste(hb, (232, 18))
    at = lambda fx, fy: (232 + round((fx - 88) * 180 / 340), 18 + round((fy - 124) * 180 / 340))
    y = 18 + hb.height + 10
    text(d, (232, y), "4 globin chains (2 alpha, 2 beta)", INK, 90)
    point(d, (262, y - 5), at(150, 380))
    text(d, (336, y), "heme group with iron (Fe) at its center", INK, 80)
    point(d, (366, y - 5), at(309, 341))
    return finish(im, d, y + 24, CC + "figs 18.5 and 18.7, CC BY 4.0")


def life_cycle():
    im, d = canvas(384, 280)
    bw = 160
    pts = [(10, 4), (214, 4), (214, 66), (214, 132), (10, 132), (10, 66)]
    steps = [("1 signal", "kidneys sense low oxygen and release EPO", "blue"),
             ("2 red marrow", "makes new red blood cells", "red"),
             ("3 circulation", "each cell lasts about 120 days", "red"),
             ("4 breakdown", "macrophages in the spleen, liver and marrow destroy old cells", "purple"),
             ("5 hemoglobin split", "globin becomes amino acids; heme gives up its iron", "cream"),
             ("iron recycled", "stored or carried back to the marrow", "green")]
    h = [box(d, *p, bw, *s) for p, s in zip(pts, steps)]
    arrow(d, [(171, 14), (213, 14)])
    for i in (1, 2):
        arrow(d, [(294, pts[i][1] + h[i]), (294, pts[i + 1][1] - 1)])
    arrow(d, [(213, 142), (171, 142)])
    arrow(d, [(90, 132), (90, pts[5][1] + h[5] + 1)])
    arrow(d, [(170, 80), (192, 80), (192, 24), (213, 24)])
    yb = pts[4][1] + h[4] + 12
    arrow(d, [(90, yb - 12), (90, yb - 1)])
    hb = box(d, 10, yb, 364, "rest of the heme", "turned into biliverdin, then bilirubin; the liver puts bilirubin into bile", "cream")
    return finish(im, d, yb + hb, BASED + "section 18.3, fig 18.8")


def clotting():
    im, d = canvas(400, 340)
    a = chain(d, 8, 4, 184, [
        ("intrinsic pathway", "starts with damage inside the vessel", "blue"),
        ("factor XII", "activates XI, which activates IX", "plain"),
        ("factor IX + VIII", "activate factor X", "plain")])
    b = chain(d, 208, 4, 184, [
        ("extrinsic pathway", "starts with damage to tissue outside the vessel", "red"),
        ("tissue factor (III)", "released by damaged tissue", "plain"),
        ("with factor VII", "activates factor X", "plain")])
    y = max(a, b) + 16
    arrow(d, [(100, a), (100, a + 8), (150, a + 8), (150, y - 1)])
    arrow(d, [(300, b), (300, b + 8), (250, b + 8), (250, y - 1)])
    end = chain(d, 80, y, 240, [
        ("common pathway: factor X", "with factor V forms prothrombinase", "purple"),
        ("prothrombin > thrombin", "prothrombinase makes the change", "purple"),
        ("fibrinogen > fibrin", "thrombin makes the change", "purple"),
        ("fibrin mesh", "factor XIII ties the strands together", "green")])
    return finish(im, d, end, BASED + "section 18.5, fig 18.14")


def blood_types():
    im, d = canvas(400, 170)
    purple, gold = EDGE["purple"], EDGE["cream"]
    for i, (name, ags, anti) in enumerate((("type A", "A", "anti-B antibodies"), ("type B", "B", "anti-A antibodies"),
                                            ("type AB", "AB", "no anti-A or anti-B"), ("type O", "", "anti-A and anti-B antibodies"))):
        x = 4 + i * 99
        cx, cy, r = x + 47, 62, 27
        text(d, (cx, 10), name, INK, 90, True)
        n = 8
        for k in range(n):
            if not ags:
                break
            ag = ags[k % len(ags)]
            ang = 2 * np.pi * k / n
            ex, ey = cx + np.cos(ang) * (r + 5), cy + np.sin(ang) * (r + 5)
            d.line((cx + np.cos(ang) * r, cy + np.sin(ang) * r, ex, ey), fill=INK)
            if ag == "A":
                d.polygon([(ex, ey - 4), (ex - 4, ey + 3), (ex + 4, ey + 3)], fill=gold, outline=INK)
            else:
                d.rectangle((ex - 3, ey - 3, ex + 3, ey + 3), fill=purple, outline=INK)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=FILL["red"], outline=INK)
        d.ellipse((cx - 10, cy - 10, cx + 10, cy + 10), outline=EDGE["red"])
        text(d, (cx, 104), {"A": "A antigens", "B": "B antigens", "AB": "A and B antigens", "": "no A or B antigens"}[ags], INK, 92, True)
        text(d, (cx, 132), "plasma: " + anti, EDGE["blue"], 90, True)
    return finish(im, d, 154, BASED + "section 18.6")


BUILDERS = {"ch14-rec-p1": receptors, "ch15-div-p1": divisions, "ch15-rec-p1": transmitters, "ch15-refl-p1": baroreflex,
            "ch17-horm-p1": hormones, "ch17-panc-p1": glucose, "ch17-pit-p1": pituitary, "ch17-thy-p1": thyroid,
            "ch17-adr-p1": adrenal, "ch18-comp-p1": tube, "ch18-comp-p2": family, "ch18-rbc-p1": rbc,
            "ch18-rbc-p2": life_cycle, "ch18-hem-p1": clotting, "ch18-type-p1": blood_types}
