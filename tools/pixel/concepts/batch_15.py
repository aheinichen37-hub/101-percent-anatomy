"""Batch 15 reading pictures: breathing, gas transport, control of breathing, liver and pancreas,
chemical and intestinal digestion. Anatomy is cut from OpenStax A&P 2e figures (keep.json hand
fixes); the graphs and flow diagrams are drawn here. Facts follow OpenStax A&P 2e chapters 22 and 23."""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_concept import canvas, FONT, INK, GREY, EDGE, FILL, arrow, px
from batch_11 import text, point, finish, CC, BASED
from batch_14 import paste, labels


def box(d, x, y, w, h, words, kind="cream", colour=INK):
    d.rectangle((x, y, x + w, y + h), fill=FILL[kind], outline=EDGE[kind])
    text(d, (x + w // 2, y + 4), words, colour, w - 6, True)


def breathing():
    im, d = canvas(440, 420)
    text(d, (110, 6), "inhaling", EDGE["blue"], 200, True)
    text(d, (330, 6), "exhaling", EDGE["red"], 200, True)
    paste(im, "22.17", [200, 48, 420, 605], 108, (56, 20))
    paste(im, "22.17", [606, 48, 838, 605], 114, (274, 20))
    for x, rows in ((4, ["diaphragm contracts and moves down", "ribs move up and out", "alveolar pressure falls below atmospheric", "air flows in"]),
                    (224, ["diaphragm relaxes and moves up", "ribs move down and in", "alveolar pressure rises above atmospheric", "air flows out"])):
        for k, words in enumerate(rows):
            text(d, (x, 302 + 24 * k), words, INK, 210)
    return finish(im, d, 398, CC + "fig 22.17, CC BY 4.0")


def volumes():
    """The blocks and the trace use the figure 22.18 volumes (an average adult male)."""
    im, d = canvas(440, 300)
    y = lambda ml: 252 - round(ml * 0.038)
    for ml in range(0, 7000, 1000):
        text(d, (4, y(ml) - 4), str(ml), GREY, 30)
    text(d, (4, 8), "mL", GREY, 30)
    for a, b, kind in ((3000, 6000, "cream"), (2500, 3000, "blue"), (1200, 2500, "green"), (0, 1200, "purple")):
        d.rectangle((34, y(b), 200, y(a)), fill=FILL[kind], outline=EDGE[kind])
    pts = [(36, 2500), (44, 3000), (52, 2500), (60, 3000), (68, 2500), (80, 6000), (94, 1200), (106, 3000), (114, 2500), (122, 3000), (130, 2500)]
    d.line([(x, y(v)) for x, v in pts], fill=INK, width=1)
    text(d, (134, y(4700)), "inspiratory reserve", INK, 64)
    text(d, (134, y(2950)), "tidal", INK, 64)
    text(d, (134, y(2150)), "expiratory reserve", INK, 64)
    text(d, (134, y(850)), "residual volume", INK, 64)
    for x, a, b, words, kind in ((210, 1200, 6000, "vital capacity 4800", "green"), (288, 0, 6000, "total lung capacity 6000", "cream"),
                                 (366, 2500, 3000, "tidal volume 500", "blue")):
        d.rectangle((x, y(b), x + 68, y(a)), fill=FILL[kind], outline=EDGE[kind])
        text(d, (x + 34, y(b) + 8 if b - a > 1000 else y(b) - 24), words, INK, 62, True)
    text(d, (220, 266), "vital capacity leaves out the residual volume", GREY, 420, True)
    return finish(im, d, 282, BASED + "fig 22.18, CC BY 4.0")


def dissociation():
    im, d = canvas(440, 300)
    X = lambda p: 50 + round(p * 3.5)
    Y = lambda s: 240 - round(s * 2.1)
    for s in range(0, 101, 20):
        d.line((X(0), Y(s), X(100), Y(s)), fill=(0xe4, 0xdc, 0xcc))
        text(d, (26, Y(s) - 4), str(s), GREY, 24)
    for p in range(0, 101, 20):
        text(d, (X(p), 245), str(p), GREY, 24, True)
    d.line((X(0), Y(105), X(0), Y(0), X(102), Y(0)), fill=INK)
    for p50, kind in ((27, "red"), (36, "blue")):
        d.line([(X(p / 2), Y(100 * (p / 2) ** 2.7 / ((p / 2) ** 2.7 + p50 ** 2.7))) for p in range(0, 201)], fill=EDGE[kind], width=2)
    text(d, (4, 4), "hemoglobin saturation with O2 (%)", INK, 220)
    text(d, (225, 258), "partial pressure of O2 (mm Hg)", INK, 240, True)
    text(d, (X(8), Y(92)), "normal", EDGE["red"], 70)
    text(d, (X(52), Y(58)), "right shift: lower pH (Bohr effect)", EDGE["blue"], 130)
    a, b = (X(40), Y(74)), (X(40), Y(58))
    arrow(d, [a, b])
    text(d, (X(41), Y(33)), "at the same pressure, more O2 is let go", INK, 130)
    return finish(im, d, 274, "drawn after OpenStax A&P 2e ch. 22, CC BY 4.0")


def co2():
    im, d = canvas(440, 320)
    box(d, 4, 24, 80, 200, "tissue cell", "cream")
    d.rectangle((96, 4, 436, 270), fill=FILL["red"], outline=EDGE["red"])
    text(d, (110, 8), "capillary plasma", EDGE["red"], 110)
    d.rounded_rectangle((150, 40, 384, 222), 40, fill=(0xe7, 0x8d, 0x8a), outline=EDGE["red"])
    text(d, (267, 46), "red blood cell", INK, 120, True)
    text(d, (30, 100), "CO2", INK, 40)
    arrow(d, [(52, 104), (172, 104)])
    text(d, (176, 100), "CO2 + water", INK, 90)
    arrow(d, [(214, 112), (214, 136)])
    text(d, (222, 118), "carbonic anhydrase", GREY, 130)
    text(d, (176, 140), "carbonic acid", INK, 100)
    arrow(d, [(214, 152), (214, 172)])
    text(d, (176, 176), "bicarbonate + H+", INK, 130)
    arrow(d, [(300, 180), (400, 180)])
    text(d, (394, 186), "out", INK, 40)
    arrow(d, [(420, 82), (330, 82)])
    text(d, (396, 62), "Cl- in", INK, 40)
    text(d, (290, 90), "chloride shift", GREY, 90)
    arrow(d, [(84, 196), (160, 196)])
    text(d, (164, 192), "some CO2", INK, 70)
    arrow(d, [(228, 196), (244, 196)])
    text(d, (250, 192), "binds hemoglobin", INK, 120)
    text(d, (220, 278), "in the lungs these steps run in reverse", GREY, 420, True)
    return finish(im, d, 296, "drawn after OpenStax A&P 2e ch. 22, CC BY 4.0")


def control():
    im, d = canvas(440, 340)
    box(d, 120, 20, 200, 34, "pons: pontine respiratory group (smooths the rhythm)", "purple")
    box(d, 120, 100, 200, 34, "medulla: dorsal respiratory group (quiet inhaling)", "blue")
    box(d, 120, 142, 200, 34, "medulla: ventral respiratory group (forced breathing)", "blue")
    text(d, (220, 6), "brainstem", GREY, 100, True)
    arrow(d, [(220, 54), (220, 99)])
    box(d, 4, 92, 96, 48, "central chemoreceptors near the medulla", "green")
    arrow(d, [(100, 116), (119, 116)])
    box(d, 340, 92, 96, 70, "peripheral chemoreceptors in the carotid and aortic bodies", "green")
    arrow(d, [(340, 118), (321, 118)])
    box(d, 70, 240, 130, 34, "diaphragm", "red")
    box(d, 240, 240, 130, 34, "intercostal muscles", "red")
    d.rectangle((114, 94, 326, 182), outline=EDGE["blue"])
    arrow(d, [(150, 182), (150, 210), (135, 210), (135, 239)])
    arrow(d, [(290, 182), (290, 210), (305, 210), (305, 239)])
    text(d, (220, 214), "nerves", GREY, 60, True)
    text(d, (220, 290), "rising CO2 (and falling pH) is the main signal to breathe more", INK, 420, True)
    return finish(im, d, 316, "drawn after OpenStax A&P 2e ch. 22, CC BY 4.0")


def lobule():
    im, d = canvas(440, 340)
    to = paste(im, "23.25", [190, 360, 625, 860], 220, (110, 4))
    labels(d, to, "left", 4, [("central vein", 40, (405, 470)), ("plates of hepatocytes", 110, (262, 530)),
                              ("sinusoids", 170, (300, 640))], 90)
    labels(d, to, "right", 346, [("portal triad:", 60, ), ("branch of portal vein", 92, (583, 535)),
                                 ("branch of hepatic artery", 132, (598, 650)), ("bile duct", 184, (574, 600))], 90)
    text(d, (220, 274), "blood flows inward: from the triads through the sinusoids to the central vein", EDGE["red"], 420, True)
    text(d, (220, 298), "bile flows outward: to the bile ducts", EDGE["green"], 420, True)
    return finish(im, d, 320, CC + "fig 23.25, CC BY 4.0")


def ducts():
    im, d = canvas(440, 360)
    G = (0x8f, 0xb2, 0x6a)
    d.polygon([(20, 20), (250, 14), (260, 50), (190, 96), (70, 122), (22, 80)], fill=(0xa2, 0x45, 0x33), outline=INK)
    text(d, (60, 30), "liver", px.BG, 60)
    d.ellipse((70, 112, 122, 190), fill=G, outline=INK)
    pipe = lambda pts, c, w: (d.line(pts, fill=INK, width=w + 2, joint="curve"), d.line(pts, fill=c, width=w, joint="curve"))
    D = (240, 270)
    d.line([(222, 196), (192, 230), (190, 280), (222, 306), (300, 308)], fill=(0xe0, 0x9a, 0x90), width=34, joint="curve")
    d.ellipse((250, 232, 420, 280), fill=(0xf6, 0xd4, 0x96), outline=INK)
    pipe([(150, 96), (180, 130), (210, 96)], G, 5)
    pipe([(114, 126), (150, 146), (180, 168)], G, 5)
    pipe([(180, 130), (180, 168), (196, 230), D], G, 5)
    pipe([(410, 256), (300, 258), D], (0xfd, 0xee, 0xd8), 5)
    pipe([D, (222, 280)], (0xc9, 0xc0, 0x7a), 7)
    d.ellipse((D[0] - 8, D[1] - 8, D[0] + 8, D[1] + 8), fill=(0xc9, 0xc0, 0x7a), outline=INK)
    for words, at, tip in (("left and right hepatic ducts", (300, 70), (204, 104)), ("common hepatic duct", (300, 116), (182, 144)),
                           ("cystic duct", (112, 214), (148, 146)), ("common bile duct", (300, 160), (190, 210)),
                           ("pancreatic duct", (330, 204), (340, 256)), ("hepatopancreatic ampulla", (60, 250), (232, 270))):
        text(d, at, words, INK, 120 if at[0] > 200 else 96)
        point(d, (at[0] - 3, at[1] + 4) if at[0] > 200 else ((at[0] + 20, at[1] - 3) if words == "cystic duct" else (at[0] + 100, at[1] + 4)), tip)
    text(d, (64, 192), "gallbladder", INK, 80)
    text(d, (330, 284), "pancreas", INK, 80)
    text(d, (262, 312), "duodenum", INK, 80)
    return finish(im, d, 328, "drawn after OpenStax A&P 2e figs 23.26, 23.27, CC BY 4.0")


def fat():
    im, d = canvas(440, 390)
    YEL, LINE = (0xf9, 0xd3, 0x88), INK
    drop = lambda x, y, r: d.ellipse((x - r, y - r, x + r, y + r), fill=YEL, outline=LINE)

    def coated(x, y, r):
        for dx, dy in ((0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1), (-1, 0), (-1, 1)):
            k = 0.72 if dx and dy else 1
            d.line((x, y, x + round(dx * k * (r + 4)), y + round(dy * k * (r + 4))), fill=EDGE["green"])
        drop(x, y, r)

    drop(48, 50, 30)
    text(d, (100, 40), "1. a large fat globule", INK, 200)
    arrow(d, [(48, 84), (48, 108)])
    for x, y in ((28, 126), (54, 130), (76, 118)):
        coated(x, y, 8)
    text(d, (100, 116), "2. bile salts emulsify it into small droplets", INK, 300)
    arrow(d, [(48, 144), (48, 168)])
    for x, y in ((30, 184), (50, 190), (68, 180)):
        coated(x, y, 4)
    text(d, (100, 174), "3. lipase breaks the fats into fatty acids and monoglycerides, carried in micelles", INK, 320)
    arrow(d, [(48, 202), (48, 224)])
    d.rectangle((20, 228, 200, 300), fill=FILL["red"], outline=EDGE["red"])
    for x in range(22, 200, 8):
        d.rectangle((x, 222, x + 4, 228), fill=FILL["red"], outline=EDGE["red"])
    for x, y in ((48, 240), (56, 250), (44, 254)):
        drop(x, y, 3)
    d.ellipse((96, 260, 122, 286), fill=(0xfb, 0xe9, 0xc8), outline=LINE)
    for x, y in ((105, 270), (113, 270), (109, 279)):
        drop(x, y, 3)
    arrow(d, [(64, 254), (94, 268)])
    text(d, (214, 236), "4. they enter the absorptive cell, are rebuilt into triglycerides and packed into chylomicrons", INK, 220)
    d.rectangle((86, 308, 136, 362), fill=(0xd9, 0xe2, 0xa2), outline=INK)
    arrow(d, [(110, 288), (110, 322)])
    for x, y in ((105, 334), (115, 338), (108, 346)):
        drop(x, y, 4)
    text(d, (214, 318), "5. chylomicrons leave the cell into a lacteal (lymph capillary)", INK, 220)
    return finish(im, d, 372, "drawn after OpenStax A&P 2e fig 23.33, CC BY 4.0")


def villi():
    im, d = canvas(440, 340)
    paste(im, "23.19", [40, 0, 275, 210], 120, (4, 40))
    to = paste(im, "23.19", [390, 8, 686, 388], 200, (130, 6))
    text(d, (64, 22), "circular folds", INK, 118, True)
    text(d, (64, 156), "each fold is covered in villi", GREY, 112, True)
    labels(d, to, "right", 346, [("villus", 14, (622, 24)), ("lacteal", 60, (609, 92)), ("capillaries", 100, (628, 150)),
                                 ("intestinal gland (crypt)", 176, (553, 236))], 90)
    text(d, (346, 222), "microvilli (brush border) cover each absorptive cell", GREY, 90)
    return finish(im, d, 300, CC + "fig 23.19, CC BY 4.0")


def large_bowel():
    im, d = canvas(440, 350)
    to = paste(im, "23.21", [165, 30, 510, 444], 220, (110, 4))
    labels(d, to, "left", 4, [("transverse colon", 50, (250, 92)), ("ascending colon", 120, (190, 195)),
                              ("cecum", 180, (200, 298)), ("appendix", 216, (250, 328))], 90)
    labels(d, to, "right", 346, [("haustra (pouches)", 50, (430, 75)), ("descending colon", 120, (492, 200)),
                                 ("sigmoid colon", 190, (430, 350)), ("rectum", 232, (350, 390)), ("anal canal", 252, (350, 430))], 90)
    text(d, (220, 282), "teniae coli: three bands of muscle run along the colon and gather it into haustra", GREY, 420, True)
    return finish(im, d, 314, CC + "fig 23.21, CC BY 4.0")


BUILDERS = {"ch22-mech-p1": breathing, "ch22-mech-p2": volumes, "ch22-gas-p1": dissociation, "ch22-gas-p2": co2,
            "ch22-reg-p1": control, "ch23-acc-p1": lobule, "ch23-acc-p2": ducts, "ch23-chem-p1": fat,
            "ch23-int-p1": villi, "ch23-int-p2": large_bowel}
