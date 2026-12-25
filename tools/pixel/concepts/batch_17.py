"""Batch 17 reading pictures: metabolism, heat loss, vitamins, kidney, bladder and nephron.
Anatomy is cut from OpenStax A&P 2e figures (keep.json hand fixes); flows, the vitamin table and
the heat-loss pictogram are drawn here. Facts follow OpenStax A&P 2e chapters 24 and 25."""
import math, os, sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_concept import canvas, box, FONT, INK, GREY, EDGE, FILL, arrow, px
from batch_11 import cut, soft, text, point, finish, CC, BASED
from batch_14 import paste, labels


def respiration():
    im, d = canvas(440, 420)
    def step(x, y, w, title, body, colour):
        return box(d, x, y, w, title, body, colour)
    text(d, (4, 4), "in the cytoplasm", EDGE["blue"], 200)
    step(4, 16, 90, "glucose", "6 carbons", "blue")
    arrow(d, [(96, 28), (122, 28)])
    step(124, 16, 112, "glycolysis", "net 2 ATP", "blue")
    arrow(d, [(238, 28), (264, 28)])
    step(266, 16, 90, "pyruvate", "2 of them", "blue")
    arrow(d, [(311, 46), (311, 76)])
    text(d, (4, 66), "in the mitochondrion", EDGE["red"], 200)
    step(266, 78, 90, "acetyl CoA", "CO2 leaves", "red")
    arrow(d, [(264, 92), (238, 92)])
    step(124, 78, 112, "Krebs cycle", "CO2 leaves, 2 ATP", "red")
    arrow(d, [(180, 110), (180, 132)])
    text(d, (188, 116), "NADH and FADH2 carry electrons", GREY, 240)
    text(d, (220, 140), "electron transport chain (inner mitochondrial membrane)", EDGE["red"], 420, True)
    art = soft("24.8-m", [163, 225, 1000, 515], 400)
    im.paste(art, (20, 156))
    k = 400 / 837
    at = lambda x, y: (20 + round((x - 163) * k), 156 + round((y - 225) * k))
    by = 156 + art.height + 6
    for words, x, spot in (("electron transport chain", 4, (320, 372)), ("ATP synthase", 340, (770, 480))):
        text(d, (x, by + 8), words, INK, 130)
        point(d, (x + 40, by + 4), at(*spot))
    text(d, (220, by + 26), "hydrogen ions flow back through ATP synthase, making most of the ATP", INK, 420, True)
    text(d, (220, by + 42), "oxygen takes the electrons at the end of the chain and forms water", EDGE["blue"], 420, True)
    return finish(im, d, by + 56, CC + "fig 24.8, CC BY 4.0")


def lipoproteins():
    im, d = canvas(440, 330)
    text(d, (110, 4), "LDL: delivers", EDGE["red"], 200, True)
    text(d, (330, 4), "HDL: carries back", EDGE["green"], 200, True)
    art = cut("23.27", [170, 20, 700, 576], 130) if False else soft("23.27", [170, 20, 700, 576], 130)
    im.paste(art, (265, 180))
    wall = soft("20.3", [30, 45, 205, 345], 82)
    im.paste(wall, (50, 156))

    def particle(x, y, fill, name):
        d.ellipse((x - 24, y - 24, x + 24, y + 24), fill=fill, outline=INK)
        text(d, (x, y - 3), name, INK, 44, True)

    particle(110, 48, FILL["red"], "LDL")
    text(d, (142, 36), "much cholesterol, out to the tissues", INK, 80)
    arrow(d, [(92, 76), (92, 152)])
    text(d, (100, 100), "too much builds up in artery walls", INK, 112)
    text(d, (138, 210), "artery wall", INK, 80)
    point(d, (136, 214), (104, 220))
    text(d, (60, 310), "\"bad\" cholesterol", EDGE["red"], 120)
    particle(330, 48, FILL["green"], "HDL")
    text(d, (362, 36), "picks up extra cholesterol", INK, 74)
    arrow(d, [(330, 76), (330, 172)])
    text(d, (338, 110), "back to the liver", INK, 96)
    text(d, (228, 236), "liver", INK, 40)
    point(d, (258, 240), (297, 282))
    text(d, (292, 310), "\"good\" cholesterol", EDGE["green"], 140)
    return finish(im, d, 320, CC + "figs 20.3 and 23.27, CC BY 4.0")


def urea():
    im, d = canvas(440, 300)
    box(d, 4, 24, 96, "amino acid", "has an amino group", "blue")
    arrow(d, [(102, 40), (168, 40)])
    text(d, (104, 24), "deamination", INK, 70)
    box(d, 170, 4, 128, "keto acid", "used for energy or to build other molecules", "green")
    arrow(d, [(135, 40), (135, 78)])
    box(d, 80, 80, 110, "ammonia", "toxic", "red")
    arrow(d, [(135, 108), (135, 126)])
    art = soft("23.27", [170, 20, 700, 576], 150)
    im.paste(art, (60, 128))
    text(d, (4, 150), "liver: urea cycle", EDGE["red"], 60)
    point(d, (44, 174), (96, 240))
    arrow(d, [(214, 196), (312, 196)])
    text(d, (222, 182), "urea, in blood", INK, 100)
    kid = soft("25.8", [345, 5, 740, 465], 100)
    im.paste(kid, (318, 134))
    text(d, (368, 120), "kidneys", EDGE["purple"], 100, True)
    text(d, (368, 254), "urea leaves in urine", INK, 110, True)
    return finish(im, d, 282, CC + "figs 23.27 and 25.8, CC BY 4.0")


def vitamins():
    im, d = canvas(440, 330)
    def column(x, head, note, colour, rows):
        y = 4 + box(d, x, 4, 214, head, note, colour) + 4
        for name, job, food in rows:
            y += box(d, x, y, 214, name, job + ". Food: " + food, colour) + 4
        return y
    a = column(4, "fat-soluble", "stored in the body; absorbed with fats", "gold" if "gold" in FILL else "red",
               [("vitamin A", "vision and healthy skin and linings", "carrots, leafy greens"),
                ("vitamin D", "absorbing calcium for bones", "fortified milk, fish; also made in sunlit skin"),
                ("vitamin E", "antioxidant that protects cells", "vegetable oils, nuts"),
                ("vitamin K", "blood clotting", "leafy greens")])
    b = column(222, "water-soluble", "mostly not stored; extra leaves in urine", "blue",
               [("B vitamins", "helpers (coenzymes) for enzymes that release energy and build cells", "whole grains, meat, eggs, leafy greens"),
                ("vitamin C", "making collagen; antioxidant", "citrus fruit, peppers")])
    return finish(im, d, max(a, b), BASED + "ch. 24, CC BY 4.0")


def heat():
    im, d = canvas(440, 300)
    SKIN, SHIRT, WOOD = (0xe8, 0xb4, 0x8c), (0x6c, 0x8f, 0xc7), (0xa9, 0x7a, 0x4c)
    def limb(a, b, w, fill):
        d.line((a, b), fill=INK, width=w + 2)
        d.line((a, b), fill=fill, width=w)
    d.rectangle((140, 196, 300, 208), fill=WOOD, outline=INK)
    for x in (150, 284):
        d.rectangle((x, 209, x + 8, 252), fill=WOOD, outline=INK)
    d.line((60, 253, 390, 253), fill=INK)
    limb((214, 188), (262, 188), 14, SHIRT)
    limb((262, 188), (264, 246), 11, SKIN)
    limb((264, 248), (278, 248), 7, INK)
    d.rounded_rectangle((200, 116, 228, 194), 9, fill=SHIRT, outline=INK)
    limb((216, 130), (232, 164), 8, SKIN)
    limb((232, 164), (258, 178), 8, SKIN)
    d.ellipse((200, 76, 234, 112), fill=SKIN, outline=INK)
    d.rectangle((224, 90, 226, 92), fill=INK)

    def wave(x0, y0, dx, dy, n=26):
        pts = []
        for i in range(n):
            s = 5 * math.sin(i / 2.2)
            pts.append((round(x0 + 2 * dx * i - dy * s / 2), round(y0 + 2 * dy * i + dx * s / 2)))
        d.line(pts, fill=EDGE["red"], width=2)
        arrow(d, [pts[-1], (round(pts[-1][0] + dx * 6), round(pts[-1][1] + dy * 6))], EDGE["red"])

    wave(196, 76, -0.9, -0.6)
    text(d, (20, 24), "radiation", EDGE["red"], 120)
    text(d, (20, 36), "heat leaves as invisible infrared waves", INK, 120)
    for y in (118, 134, 150):      # wind past the body
        d.line((150, y, 188, y), fill=EDGE["blue"])
        arrow(d, [(188, y), (196, y)], EDGE["blue"])
        d.line((236, y - 6, 290, y - 6), fill=EDGE["blue"])
        arrow(d, [(290, y - 6), (300, y - 6)], EDGE["blue"])
    text(d, (308, 116), "convection", EDGE["blue"], 120)
    text(d, (308, 128), "moving air or water carries heat off the skin", INK, 126)
    for x, y in ((236, 68), (248, 54), (244, 38)):
        d.polygon([(x, y - 7), (x + 4, y + 1), (x - 4, y + 1)], fill=(0x7c, 0xc4, 0xf0))
        d.ellipse((x - 4, y - 2, x + 4, y + 5), fill=(0x7c, 0xc4, 0xf0), outline=INK)
    arrow(d, [(254, 60), (268, 40)], EDGE["blue"])
    text(d, (282, 24), "evaporation", EDGE["blue"], 120)
    text(d, (282, 36), "sweat takes heat with it as it turns to vapor", INK, 150)
    for x in (208, 220, 232):
        arrow(d, [(x, 190), (x, 214)], EDGE["red"])
    text(d, (10, 182), "conduction", EDGE["red"], 120)
    text(d, (10, 194), "heat passes by direct contact into the cold bench", INK, 122)
    return finish(im, d, 264, BASED + "ch. 24, CC BY 4.0")


def kidney():
    im, d = canvas(440, 340)
    to = paste(im, "25.8", [345, 5, 740, 465], 230, (105, 6))
    labels(d, to, "left", 4, [("minor calyx", 36, (551, 147)), ("major calyx", 80, (540, 176)), ("hilum", 116, (459, 196)),
                              ("renal pelvis", 152, (519, 229)), ("ureter", 250, (411, 375)),
                              ("renal papilla", 204, (528, 296))], 90)
    labels(d, to, "right", 346, [("renal medulla (all the pyramids)", 82, (634, 140)),
                                 ("renal column", 196, (574, 326)), ("renal pyramid", 162, (608, 280)),
                                 ("renal cortex", 232, (650, 350)), ("renal capsule", 266, (640, 400))], 90)
    return finish(im, d, 290, CC + "fig 25.8, CC BY 4.0")


def bladder():
    im, d = canvas(440, 300)
    to = paste(im, "25.4", [95, 0, 510, 500], 210, (115, 4))
    labels(d, to, "left", 4, [("ureter", 30, (139, 70)), ("detrusor muscle", 84, (208, 224)),
                              ("ureter openings", 130, (261, 268), (337, 270)), ("internal urethral sphincter", 182, (291, 345))], 100)
    labels(d, to, "right", 340, [("trigone", 150, (303, 285)), ("external urethral sphincter", 212, (350, 420)),
                                 ("urethra", 248, (303, 470))], 96)
    return finish(im, d, 260, CC + "fig 25.4, CC BY 4.0")


def nephron():
    im, d = canvas(440, 420)
    to = paste(im, "25.10", [100, 25, 700, 960], 240, (100, 4))
    labels(d, to, "left", 4, [("efferent arteriole", 8, (187, 66)), ("glomerulus", 40, (252, 110)),
                              ("afferent arteriole", 66, (185, 179)), ("glomerular capsule", 96, (228, 208)),
                              ("proximal convoluted tubule", 130, (357, 180)),
                              ("nephron loop: descending limb", 232, (443, 570)),
                              ("vasa recta (capillaries beside the loop)", 318, (425, 700))], 90)
    labels(d, to, "right", 346, [("peritubular capillaries", 8, (596, 70)), ("distal convoluted tubule", 48, (545, 125)),
                                 ("collecting duct", 150, (650, 450)), ("nephron loop: ascending limb", 232, (512, 570))], 90)
    return finish(im, d, 386, CC + "fig 25.10, CC BY 4.0")


BUILDERS = {"ch24-carb-p1": respiration, "ch24-lip-p1": lipoproteins, "ch24-lip-p2": urea, "ch24-nut-p1": vitamins,
            "ch24-state-p1": heat, "ch25-anat-p1": kidney, "ch25-anat-p2": bladder, "ch25-neph-p1": nephron}
