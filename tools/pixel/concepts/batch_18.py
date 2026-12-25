"""Batch 18 reading pictures: kidney physiology, fluids and the reproductive system. Anatomy is
cut from OpenStax A&P 2e figures (keep.json hand fixes); flows, charts and the gamete diagram are
drawn here. Facts follow OpenStax A&P 2e chapters 25 to 27."""
import math, os, sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_concept import canvas, box, FONT, INK, GREY, EDGE, FILL, arrow, px
from batch_11 import soft, text, point, finish, CC, BASED
from batch_14 import paste, labels

PURPLE = (0x7a, 0x3f, 0xb0)


def fat_arrow(d, a, b, colour):
    """A short 3-px arrow in any direction."""
    d.line((a, b), fill=colour, width=3)
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    tip = (b[0] + 4 * math.cos(ang), b[1] + 4 * math.sin(ang))
    d.polygon([tip] + [(b[0] - 3 * math.cos(ang) + s * 5 * math.sin(ang), b[1] - 3 * math.sin(ang) - s * 5 * math.cos(ang))
                       for s in (1, -1)], fill=colour, outline=INK)


def physiology():
    im, d = canvas(440, 440)
    to = paste(im, "25.10", [100, 25, 700, 960], 240, (100, 4))
    moves = [((255, 120), (312, 158), INK), ((420, 100), (388, 42), EDGE["green"]), ((447, 500), (380, 500), EDGE["green"]),
             ((565, 105), (610, 66), EDGE["green"]), ((628, 195), (580, 195), PURPLE), ((652, 560), (584, 560), EDGE["blue"])]
    for a, b, c in moves:
        fat_arrow(d, to(*a), to(*b), c)
    def note(x, y, words, colour, spot):
        text(d, (x, y), words, colour, 90)
        point(d, (x + 92 if x < 100 else x - 2, y + 2), to(*spot))
    note(4, 30, "1. filtration: blood to capsule at the glomerulus", INK, (270, 130))
    note(346, 4, "2. reabsorption: tubule back to blood", EDGE["green"], (600, 70))
    note(4, 190, "water and salt are also reabsorbed along the nephron loop", EDGE["green"], (400, 495))
    note(346, 60, "3. secretion: blood into the tubule", PURPLE, (615, 195))
    note(346, 230, "collecting duct: aquaporins let water back out when ADH is present", EDGE["blue"], (600, 555))
    text(d, (220, 372), "green: reabsorbed, back to the blood", EDGE["green"], 420, True)
    text(d, (220, 384), "purple: secreted into the tubule. what stays in the tubule leaves as urine", PURPLE, 420, True)
    return finish(im, d, 396, CC + "fig 25.10, CC BY 4.0")


def raas():
    im, d = canvas(440, 420)
    def step(y, title, body, colour, x=110, w=220):
        return box(d, x, y, w, title, body, colour)
    y = 4
    for i, (t, b, c) in enumerate((("low blood pressure", "", "red"), ("kidneys release renin", "from juxtaglomerular cells", "green"),
                                   ("angiotensin I", "renin cuts it from angiotensinogen (made by the liver)", "blue"),
                                   ("angiotensin II", "ACE, mostly in the lungs, converts angiotensin I", "blue"))):
        if i:
            arrow(d, [(220, y - 9), (220, y - 1)])
        y += step(y, t, b, c) + 10
    d.line((220, y - 10, 220, y - 4), fill=INK)
    d.line((110, y - 4, 330, y - 4), fill=INK)
    arrow(d, [(110, y - 4), (110, y + 8)])
    arrow(d, [(330, y - 4), (330, y + 8)])
    top = y + 10
    a = top + box(d, 20, top, 180, "vasoconstriction", "arterioles narrow", "red")
    b = top + box(d, 240, top, 180, "aldosterone", "released by the adrenal cortex", "green")
    arrow(d, [(330, b + 1), (330, b + 12)])
    c = b + 14 + box(d, 240, b + 14, 180, "sodium and water kept", "blood volume goes up", "green")
    end = c + 16
    d.line((110, a + 1, 110, end - 8), fill=INK)
    d.line((330, c + 1, 330, end - 8), fill=INK)
    d.line((110, end - 8, 330, end - 8), fill=INK)
    arrow(d, [(220, end - 8), (220, end)])
    end += 2 + box(d, 110, end + 2, 220, "blood pressure rises", "", "red")
    kid = soft("25.8", [345, 5, 740, 465], 70)
    im.paste(kid, (20, 30))
    return finish(im, d, end + 2, BASED + "ch. 25, kidney from fig 25.8, CC BY 4.0")


def acid_base():
    im, d = canvas(440, 270)
    y = 40
    for x, w, t, b, c in ((4, 100, "CO2 + H2O", "carbon dioxide and water", "blue"), (156, 116, "H2CO3", "carbonic acid", "red"),
                          (324, 112, "H+ + HCO3-", "hydrogen ion and bicarbonate", "green")):
        box(d, x, y, w, t, b, c)
    for x0, x1 in ((108, 152), (276, 320)):
        arrow(d, [(x0, y + 8), (x1, y + 8)])
        arrow(d, [(x1, y + 18), (x0, y + 18)])
    text(d, (220, 8), "the bicarbonate buffer runs both ways", INK, 420, True)
    arrow(d, [(54, 130), (54, 82)])
    box(d, 4, 132, 190, "lungs control CO2", "breathing faster blows off CO2 and raises pH; slower keeps CO2 and lowers pH. minutes", "blue")
    arrow(d, [(380, 130), (380, 82)])
    box(d, 246, 132, 190, "kidneys control H+ and HCO3-", "they excrete H+ and save or make bicarbonate. hours to days", "green")
    return finish(im, d, 200, BASED + "ch. 26, CC BY 4.0")


def electrolytes():
    im, d = canvas(440, 320)
    d.rectangle((250, 20, 436, 260), fill=FILL["red"], outline=EDGE["red"])
    text(d, (343, 28), "blood (in a vessel)", EDGE["red"], 180, True)
    d.ellipse((24, 40, 224, 240), fill=FILL["blue"], outline=INK, width=2)
    text(d, (124, 24), "outside the cell (extracellular)", GREY, 220, True)
    text(d, (124, 64), "inside the cell", EDGE["blue"], 180, True)

    def ion(x, y, name, colour, r=18):
        d.ellipse((x - r, y - r, x + r, y + r), fill=FILL[colour], outline=INK)
        text(d, (x, y - 3), name, INK, 40, True)

    for x, y in ((80, 110), (124, 140), (70, 170)):
        ion(x, y, "K+", "green")
    for x, y in ((160, 108), (112, 196)):
        ion(x, y, "HPO4", "green")
    for x, y, n in ((22, 40, "Na+"), (226, 62, "Cl-"), (20, 236, "Cl-"), (228, 228, "Na+")):
        ion(x, y, n, "red", 16)
    for y, n, words in ((60, "Na+", "sodium"), (100, "Cl-", "chloride"), (140, "Ca2+", "calcium"), (180, "Mg2+", "magnesium"), (220, "HCO3-", "bicarbonate")):
        ion(284, y, n, "red" if y < 120 else "green", 15)
        text(d, (310, y - 3), words, INK, 110)
    d.ellipse((149, 169, 193, 213), fill=FILL["purple"], outline=INK)
    text(d, (171, 188), "nucleus", INK, 60, True)
    text(d, (124, 258), "main ions inside: potassium and phosphate", INK, 250, True)
    text(d, (124, 278), "main ions outside: sodium and chloride", INK, 250, True)
    return finish(im, d, 292, BASED + "ch. 26, CC BY 4.0")


def fluid_compartments():
    im, d = canvas(440, 220)
    text(d, (220, 8), "total body water", INK, 420, True)
    d.rectangle((20, 22, 420, 52), fill=(0xe4, 0xdc, 0xf0), outline=INK)
    d.rectangle((20, 70, 286, 110), fill=FILL["blue"], outline=INK)
    d.rectangle((287, 70, 420, 110), fill=FILL["red"], outline=INK)
    text(d, (153, 82), "intracellular fluid (inside cells)", EDGE["blue"], 250, True)
    text(d, (153, 94), "about two thirds", INK, 250, True)
    text(d, (353, 82), "extracellular fluid", EDGE["red"], 130, True)
    text(d, (353, 94), "about one third", INK, 130, True)
    d.line((287, 111, 200, 140), fill=GREY)
    d.line((420, 111, 420, 140), fill=GREY)
    d.rectangle((200, 140, 370, 180), fill=(0xf7, 0xd8, 0xd8), outline=INK)
    d.rectangle((371, 140, 420, 180), fill=(0xe0, 0x6a, 0x62), outline=INK)
    text(d, (285, 152), "interstitial fluid", INK, 160, True)
    text(d, (285, 164), "between cells", GREY, 160, True)
    text(d, (396, 156), "plasma", INK, 46, True)
    return finish(im, d, 190, BASED + "ch. 26, CC BY 4.0")


def water_balance():
    im, d = canvas(440, 250)
    d.polygon([(220, 150), (196, 196), (244, 196)], fill=(0xbb, 0xb4, 0xa8), outline=INK)
    d.line((60, 148, 380, 148), fill=INK, width=4)
    for x0, colour in ((20, "blue"), (240, "gold")):
        fill = FILL["blue"] if colour == "blue" else (0xf7, 0xe6, 0xb0)
        d.rectangle((x0, 40, x0 + 180, 145), fill=fill, outline=INK)
    text(d, (110, 24), "water in", EDGE["blue"], 160, True)
    text(d, (330, 24), "water out", INK, 160, True)
    for i, s in enumerate(("drinks", "food", "metabolic water (made by cells)")):
        text(d, (110, 54 + 24 * i), s, INK, 170, True)
    for i, s in enumerate(("urine", "sweat", "breath", "skin (evaporation)", "feces")):
        text(d, (330, 52 + 18 * i), s, INK, 170, True)
    text(d, (220, 210), "balance: water taken in and made equals water lost", INK, 420, True)
    return finish(im, d, 224, BASED + "ch. 26, CC BY 4.0")


def cycle():
    im, d = canvas(440, 520)
    X0, X1 = 70, 420
    X = lambda day: round(X0 + (X1 - X0) * (day - 1) / 27)

    def curve(base, h, pts, colour):
        d.line([(X(a), round(base - h * v)) for a, v in pts], fill=colour, width=2)

    def axis(base, h):
        d.line((X0, base - h, X0, base), fill=INK)
        d.line((X0, base, X1, base), fill=INK)

    # pituitary hormones
    text(d, (4, 6), "pituitary hormones", INK, 200)
    text(d, (250, 6), "LH", EDGE["red"], 30)
    text(d, (290, 6), "FSH", PURPLE, 30)
    axis(92, 74)
    curve(92, 74, [(1, .14), (6, .16), (11, .16), (12.5, .35), (13.5, 1.0), (14.5, .35), (16, .13), (21, .11), (28, .14)], EDGE["red"])
    curve(92, 74, [(1, .2), (4, .26), (8, .19), (11, .16), (13.5, .46), (15, .18), (18, .1), (24, .08), (28, .2)], PURPLE)
    text(d, (X(13.5) - 52, 24), "LH surge", EDGE["red"], 60)
    # ovarian hormones
    text(d, (4, 102), "ovarian hormones", INK, 200)
    text(d, (250, 102), "estrogen", EDGE["blue"], 60)
    text(d, (320, 102), "progesterone", EDGE["green"], 80)
    axis(188, 72)
    curve(188, 72, [(1, .12), (5, .15), (8, .32), (11, .7), (12.5, .95), (14, .45), (16, .28), (21, .6), (25, .4), (28, .12)], EDGE["blue"])
    curve(188, 72, [(1, .06), (12, .06), (14, .1), (17, .45), (21, .85), (24, .65), (28, .08)], EDGE["green"])
    # ovarian cycle
    text(d, (4, 198), "ovary", INK, 60)
    for a, b, name, c in ((1, 13.5, "follicular phase", "blue"), (14.5, 28, "luteal phase", "green")):
        d.rectangle((X(a), 196, X(b), 208), fill=FILL[c], outline=INK)
        text(d, ((X(a) + X(b)) // 2, 199), name, INK, 140, True)
    for crop, day, name in (([729, 551, 888, 712], 8, "growing follicle"), ([431, 551, 591, 712], 14, "ovulation"),
                            ([124, 551, 284, 712], 22, "corpus luteum")):
        art = soft("27.12", crop, 46)
        im.paste(art, (X(day) - 23, 214))
        text(d, (X(day), 266), name, INK, 90, True)
    # uterine cycle
    text(d, (4, 300), "uterus: lining thickness", INK, 200)
    base = 372
    wall = [(1, .55), (3, .25), (5, .15), (9, .4), (14, .65), (18, .82), (23, .95), (26, .9), (28, .6)]
    d.polygon([(X(a), round(base - 56 * v)) for a, v in wall] + [(X(28), base), (X(1), base)], fill=(0xe7, 0x93, 0x8c), outline=INK)
    for a, b, name, c in ((1, 5.5, "menses", "red"), (5.5, 14.5, "proliferative", "blue"), (14.5, 28, "secretory", "green")):
        d.rectangle((X(a), base + 4, X(b), base + 16), fill=FILL[c], outline=INK)
        text(d, ((X(a) + X(b)) // 2, base + 7), name, INK, 130, True)
    # day axis and ovulation line
    for day in (1, 7, 14, 21, 28):
        d.line((X(day), 394, X(day), 398), fill=INK)
        text(d, (X(day), 402), str(day), INK, 20, True)
    d.line((X0, 394, X1, 394), fill=INK)
    text(d, (220, 414), "day of the cycle (ovulation about day 14)", INK, 300, True)
    for y in range(18, 394, 6):
        if not (194 <= y <= 296):
            d.line((X(14), y, X(14), y + 2), fill=GREY)
    return finish(im, d, 424, CC + "figs 27.12 and 27.15, CC BY 4.0")


def female():
    im, d = canvas(440, 330)
    to = paste(im, "27.14", [420, 122, 860, 492], 240, (100, 4))
    labels(d, to, "left", 4, [("ampulla", 24, (503, 182)), ("uterine tube", 54, (560, 175)), ("fimbriae", 112, (490, 232)),
                              ("ovary", 148, (515, 245)), ("cervix", 210, (660, 378)), ("vagina", 250, (664, 440))], 80)
    labels(d, to, "right", 346, [("fundus of uterus", 16, (668, 180)), ("body of uterus", 56, (676, 262)),
                                 ("endometrium (lining)", 104, (668, 228)), ("myometrium (muscle)", 154, (697, 232)),
                                 ("perimetrium (outer layer)", 204, (690, 312))], 90)
    return finish(im, d, 310, CC + "fig 27.14, CC BY 4.0")


def gametes():
    im, d = canvas(440, 460)
    MALE, FEM = FILL["blue"], FILL["red"]

    def cell(x, y, r, fill, label):
        d.ellipse((x - r, y - r, x + r, y + r), fill=fill, outline=INK)
        text(d, (x, y - 3), label, INK, 30, True)

    text(d, (110, 4), "spermatogenesis (testis)", EDGE["blue"], 210, True)
    text(d, (330, 4), "oogenesis (ovary)", EDGE["red"], 210, True)
    d.line((220, 4, 220, 420), fill=GREY)
    # male
    cell(110, 34, 13, MALE, "2n"); text(d, (128, 31), "spermatogonium", INK, 90)
    arrow(d, [(110, 48), (110, 76)])
    cell(110, 90, 13, MALE, "2n"); text(d, (128, 83), "primary spermatocyte", INK, 80)
    for x in (42, 178):
        arrow(d, [(110, 104), (x, 140)])
        cell(x, 154, 12, MALE, "n")
    text(d, (110, 150), "secondary spermatocytes", INK, 100, True)
    for x, p in ((22, 42), (66, 42), (154, 178), (198, 178)):
        arrow(d, [(p, 168), (x, 212)])
        cell(x, 224, 10, MALE, "n")
    text(d, (110, 242), "4 spermatids", INK, 120, True)
    sperm = soft("27.5", [50, 516, 82, 722], 12)
    for x in (22, 66, 154, 198):
        arrow(d, [(x, 254), (x, 268)])
        im.paste(sperm, (x - 6, 272))
    text(d, (110, 358), "4 sperm", INK, 120, True)
    # female
    cell(300, 34, 13, FEM, "2n"); text(d, (318, 31), "oogonium", INK, 90)
    arrow(d, [(300, 48), (300, 76)])
    cell(300, 90, 15, FEM, "2n"); text(d, (320, 87), "primary oocyte", INK, 110)
    arrow(d, [(300, 106), (300, 140)])
    cell(300, 158, 17, FEM, "n"); text(d, (226, 145), "secondary oocyte", INK, 46)
    arrow(d, [(312, 104), (380, 146)])
    cell(388, 154, 7, FEM, ""); text(d, (388, 166), "polar body", INK, 80, True)
    arrow(d, [(300, 176), (300, 262)])
    text(d, (228, 200), "meiosis II finishes only if a sperm fertilizes it", GREY, 66)
    cell(300, 282, 19, FEM, "n"); text(d, (324, 279), "ovum", INK, 50)
    arrow(d, [(315, 176), (380, 236)])
    cell(388, 244, 7, FEM, ""); text(d, (388, 256), "polar body", INK, 80, True)
    text(d, (330, 358), "1 ovum + polar bodies", INK, 180, True)
    text(d, (220, 432), "n = half the chromosomes (23); 2n = the full set (46)", INK, 420, True)
    return finish(im, d, 444, CC + "fig 27.5 (sperm) and ch. 27, CC BY 4.0")


def testis():
    im, d = canvas(440, 640)
    to = paste(im, "27.4", [135, 92, 655, 750], 210, (115, 4))
    labels(d, to, "left", 4, [("ductus deferens", 120, (232, 420)), ("epididymis", 180, (265, 490))], 90)
    labels(d, to, "right", 346, [("seminiferous tubules", 130, (480, 500)), ("epididymis (head)", 96, (545, 332))], 90)
    text(d, (220, 276), "cross-section of one seminiferous tubule (micrograph)", EDGE["purple"], 420, True)
    to = paste(im, "27.5", [462, 104, 882, 574], 240, (100, 290))
    labels(d, to, "left", 4, [("Sertoli cell", 370, (484, 356)), ("developing sperm: spermatogonia", 420, (476, 382)),
                              ("Leydig cells (outside the tubule)", 490, (484, 492), (493, 507))], 90)
    labels(d, to, "right", 346, [("lumen", 380, (662, 336)), ("developing sperm: spermatids", 430, (790, 395))], 90)
    return finish(im, d, 566, CC + "figs 27.4 and 27.5, CC BY 4.0")


def male():
    im, d = canvas(460, 340)
    to = paste(im, "27.2", [180, 560, 782, 1048], 296, (68, 4))
    labels(d, to, "left", 4, [("ductus deferens", 30, (372, 655)), ("urinary bladder", 68, (455, 662)),
                              ("urethra", 150, (410, 797)), ("penis", 200, (232, 870))], 64)
    labels(d, to, "right", 372, [("seminal vesicle", 52, (562, 650)), ("ejaculatory duct", 96, (533, 728)),
                                 ("prostate gland", 130, (552, 758)), ("bulbo-urethral gland", 166, (538, 796))], 84)
    return finish(im, d, 252, CC + "fig 27.2, CC BY 4.0")


BUILDERS = {"ch25-phys-p1": physiology, "ch25-reg-p1": raas, "ch26-ab-p1": acid_base, "ch26-elec-p1": electrolytes,
            "ch26-fl-p1": fluid_compartments, "ch26-water-p1": water_balance, "ch27-cyc-p1": cycle,
            "ch27-fem-p1": female, "ch27-gam-p1": gametes, "ch27-male-p1": testis, "ch27-male-p2": male}
