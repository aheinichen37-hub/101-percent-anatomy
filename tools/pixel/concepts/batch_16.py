"""Batch 16 reading pictures: the mouth and salivary glands, the gut wall, gut movements and the
stomach. Anatomy is cut from OpenStax A&P 2e figures (keep.json hand fixes); the gut-wall section
and the movement strips are drawn here. Facts follow OpenStax A&P 2e chapter 23."""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_concept import canvas, FONT, INK, GREY, EDGE, FILL, arrow, px
from batch_11 import text, point, finish, CC, BASED
from batch_14 import paste, labels


def mouth():
    im, d = canvas(440, 540)
    to = paste(im, "23.7", [185, 12, 675, 810], 190, (125, 4))
    labels(d, to, "left", 4, [("hard palate", 86, (372, 262)), ("soft palate", 116, (384, 318)),
                              ("molars", 164, (258, 495)), ("premolars", 200, (298, 590)),
                              ("canine", 232, (345, 655)), ("incisors", 260, (410, 668))], 80)
    labels(d, to, "right", 356, [("uvula", 120, (447, 372)), ("tongue (underside)", 180, (520, 480))], 80)
    to = paste(im, "23.9", [105, 30, 560, 450], 210, (115, 318))
    labels(d, to, "left", 4, [("sublingual gland", 440, (205, 335))], 90)
    labels(d, to, "right", 346, [("parotid gland", 360, (480, 160)), ("submandibular gland", 450, (320, 340))], 90)
    return finish(im, d, 522, CC + "figs 23.7 and 23.9, CC BY 4.0")


def gut_wall():
    im, d = canvas(440, 340)
    cx, cy = 130, 150
    for r, fill, edge in ((118, (0xf2, 0xe3, 0xcf), INK), (110, (0xd9, 0x6e, 0x5c), INK), (86, (0xc9, 0x58, 0x4a), INK),
                          (62, (0xf4, 0xd9, 0xb8), INK), (40, (0xe7, 0x93, 0x8c), INK), (20, px.BG, INK)):
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=fill, outline=edge)
    import math
    for n, r in ((18, 86), (12, 52)):    # the two nerve plexuses: myenteric between the muscle layers, submucosal
        for i in range(n):
            a = 2 * math.pi * i / n
            x, y = cx + round(r * math.cos(a)), cy + round(r * math.sin(a))
            d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(0xf7, 0xd0, 0x3c), outline=INK)
    text(d, (cx, cy - 4), "lumen", INK, 40, True)
    for words, y, r, ang in (("serosa (outer covering)", 24, 114, -50), ("muscularis: longitudinal muscle", 58, 100, -38),
                             ("myenteric plexus", 92, 86, -20), ("muscularis: circular muscle", 126, 74, -8),
                             ("submucosa", 170, 57, 16), ("submucosal plexus", 204, 52, 30), ("mucosa", 244, 30, 60)):
        a = math.radians(ang)
        text(d, (286, y), words, INK, 150)
        point(d, (283, y + 4), (cx + round(r * math.cos(a)), cy + round(r * math.sin(a))))
    text(d, (220, 290), "gut wall cut across, from the lumen out: mucosa, submucosa, muscularis, serosa", GREY, 420, True)
    return finish(im, d, 320, "drawn after OpenStax A&P 2e fig 23.3, CC BY 4.0")


def movements():
    im, d = canvas(440, 340)
    WALL, FOOD = (0xe7, 0x93, 0x8c), (0xc9, 0xa2, 0x4a)

    def tube(x, y, squeezes):
        """A tube 190 px long; squeezes are x offsets where the wall pinches in."""
        half = lambda i: 24 - max([0] + [round(17 * max(0, 1 - abs(i - s) / 30)) for s in squeezes])
        top = [(x + i, y - half(i)) for i in range(0, 191, 2)]
        bot = [(x + i, y + half(i)) for i in range(190, -1, -2)]
        d.polygon(top + bot, fill=FILL["red"])
        for line in (top, bot):
            d.line(line, fill=INK, width=5)
            d.line(line, fill=WALL, width=3)

    def food(x, y, w):
        d.ellipse((x - w, y - 9, x + w, y + 9), fill=FOOD, outline=INK)

    text(d, (110, 6), "peristalsis", EDGE["red"], 200, True)
    text(d, (330, 6), "segmentation", EDGE["blue"], 200, True)
    for k, (sq, at) in enumerate((((30,), 70), ((75,), 114), ((120,), 158))):
        y = 58 + 78 * k
        tube(14, y, sq)
        food(14 + at, y, 18)
        arrow(d, [(14 + sq[0] - 8, y - 34), (14 + sq[0] + 24, y - 34)])
    for k, (sq, bits) in enumerate((((95,), ((48, 26), (142, 26))), ((48, 142), ((22, 10), (95, 26), (168, 10))),
                                    ((95,), ((48, 26), (142, 26))))):
        y = 58 + 78 * k
        tube(236, y, sq)
        for at, w in bits:
            food(236 + at, y, w)
    text(d, (110, 252), "a wave of squeezing pushes the food one way, forward", INK, 200, True)
    text(d, (330, 252), "alternate squeezes split and rejoin it, mixing it in place", INK, 200, True)
    return finish(im, d, 312, "drawn after OpenStax A&P 2e ch. 23, CC BY 4.0")


def stomach():
    im, d = canvas(440, 500)
    to = paste(im, "23.15", [115, 22, 760, 600], 250, (95, 8))
    labels(d, to, "left", 4, [("cardia", 40, (455, 110)), ("rugae", 150, (470, 430)),
                              ("pyloric sphincter", 196, (235, 455)), ("pylorus", 228, (265, 470))], 80)
    labels(d, to, "right", 360, [("fundus", 30, (630, 85)), ("body", 110, (690, 280))], 76)
    text(d, (220, 244), "a gastric gland", EDGE["purple"], 200, True)
    to = paste(im, "23.16", [735, 60, 926, 408], 110, (165, 262))
    labels(d, to, "left", 4, [("parietal cells", 278, (766, 97)), ("chief cells", 340, (765, 240)),
                              ("G cells (enteroendocrine)", 408, (781, 348))], 100)
    text(d, (300, 270), "mucous neck cells sit near the top of the gland, where it opens into a gastric pit", GREY, 130)
    return finish(im, d, 480, CC + "figs 23.15 and 23.16, CC BY 4.0")


BUILDERS = {"ch23-mouth-p1": mouth, "ch23-ovr-p1": gut_wall, "ch23-ovr-p2": movements, "ch23-stom-p1": stomach}
