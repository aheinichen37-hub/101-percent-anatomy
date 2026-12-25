"""Batch 9 reading pictures: panels cut from OpenStax figures in keep mode (keep_art.py) with the
reading's own terms, plus two idea pictures (action potential graph, chemical synapse)."""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_concept import canvas, credit, FONT, INK, EDGE, px
import numpy as np
from PIL import Image
import cv2
import keep_art
from batch_7 import sheet


def org():
    crop, k = (185, 20, 540, 560), 0.62
    a = keep_art.art("12.2", crop, (round(355 * k), round(540 * k)), px.OUTLINE, px.BG)
    hsv = cv2.cvtColor(a, cv2.COLOR_RGB2HSV)
    yellow = (hsv[..., 0] > 10) & (hsv[..., 0] < 35) & (hsv[..., 1] > 70)
    cns = np.zeros(a.shape[:2], bool)
    for x0, y0, x1, y1 in ((310, 28, 405, 106), (357, 100, 368, 430)):      # brain, spinal cord
        cns[int((y0 - 20) * k):int((y1 - 20) * k), int((x0 - 185) * k):int((x1 - 185) * k) + 1] = True
    a[yellow & cns] = (0x2f, 0x6f, 0xd0)
    W, H = a.shape[1] + 92, a.shape[0] + 16
    im, d = canvas(W, H)
    im.paste(Image.fromarray(a), (0, 8))
    for text, (x, y), col in (("CNS: brain", (362, 60), "blue"), ("CNS: spinal cord", (362, 122), "blue"),
                              ("PNS: ganglion", (355, 292), "gold"), ("PNS: nerve", (274, 362), "gold")):
        sx, sy = round((x - 185) * k), round((y - 20) * k) + 8
        d.line((a.shape[1] + 2, sy, sx, sy), fill=INK)
        d.rectangle((sx - 1, sy - 1, sx, sy), fill=INK)
        d.text((a.shape[1] + 5, sy - 4), text.upper(), font=FONT, fill=EDGE.get(col, INK))
    return credit(im, d, "Adapted from OpenStax Anatomy and Physiology 2e, fig 12.2, CC BY 4.0")


def cell1():
    return sheet([("A multipolar neuron", "12.8", (100, 15, 660, 455), 0.55,
                   [("dendrites", (232, 78)), ("soma", (268, 130)), ("axon hillock", (345, 168)),
                    ("initial segment", (398, 178)), ("axon", (480, 186)), ("node of Ranvier", (540, 199)),
                    ("myelin sheath", (592, 320)), ("axon terminals", (575, 392))])], 1, "fig 12.8")


def cell2():
    return sheet([
        ("CNS: astrocyte", "12.11", (90, 90, 400, 345), 0.42, []),
        ("CNS: oligodendrocyte", "12.11", (360, 310, 660, 560), 0.42, []),
        ("CNS: microglia", "12.11", (170, 25, 265, 120), 1.0, []),
        ("CNS: ependymal cells", "12.11", (10, 385, 210, 600), 0.5, []),
        ("PNS: Schwann cells", "12.12", (200, 325, 700, 495), 0.34, []),
        ("PNS: satellite cells", "12.12", (170, 15, 475, 325), 0.34, []),
    ], 2, "figs 12.11 and 12.12")


def cn():
    return sheet([("Underside of the brain", "13.23", (215, 20, 660, 545), 0.62,
                   [("I olfactory", (405, 100)), ("II optic", (450, 214)), ("III oculomotor", (416, 274)),
                    ("IV trochlear", (398, 290)), ("V trigeminal", (488, 326)), ("VI abducens", (417, 368)),
                    ("VII facial", (476, 372)), ("VIII vestibulocochlear", (485, 386)),
                    ("IX glossopharyngeal", (486, 406)), ("X vagus", (490, 428)),
                    ("XI accessory", (388, 475)), ("XII hypoglossal", (403, 421))])], 1, "fig 13.23", margin=96)


def cns1():
    return sheet([("Left side of the brain", "13.7", (50, 75, 545, 600), 0.5,
                   [("frontal lobe", (155, 190)), ("precentral gyrus", (297, 165)), ("central sulcus", (325, 173)),
                    ("postcentral gyrus", (346, 186)), ("parietal lobe", (400, 160)), ("occipital lobe", (465, 298)),
                    ("temporal lobe", (300, 330)), ("cerebellum", (440, 400)), ("brainstem", (385, 462))])],
                 1, "fig 13.7", margin=84)


def cns2():
    return sheet([
        ("Cut down the middle", "13.12", (20, 30, 815, 610), 0.3,
         [("corpus callosum", (320, 249)), ("midbrain", (425, 405)), ("pons", (455, 483)),
          ("medulla oblongata", (524, 556))]),
        ("Diencephalon", "13.11", (200, 170, 640, 500), 0.42,
         [("thalamus", (410, 345)), ("hypothalamus", (385, 415))]),
        ("Cerebellum (side view)", "13.7", (180, 270, 545, 600), 0.35, [("cerebellum", (440, 405))]),
    ], 1, "figs 13.7, 13.11 and 13.12", margin=84)


def thigh():
    return sheet([
        ("Right thigh, front", "11.29r", (115, 170, 235, 420), 0.8,
         [("adductor longus", (195, 218)), ("gracilis", (206, 240)), ("adductor magnus", (199, 263)),
          ("sartorius", (192, 270)), ("rectus femoris", (165, 295)), ("vastus medialis", (197, 343)),
          ("vastus lateralis", (148, 348))]),
        ("Deep, from the front", "11.29r", (125, 640, 265, 900), 0.6,
         [("adductor brevis", (204, 744)), ("adductor longus", (213, 790))]),
        ("Back of the thigh", "11.29r", (545, 740, 690, 940), 0.8,
         [("biceps femoris", (632, 805)), ("semitendinosus", (608, 832)), ("semimembranosus", (598, 828))]),
    ], 2, "fig 11.29", margin=76)


def action():
    W, H = 300, 196
    im, d = canvas(W, H)
    x0, top, dx = 34, 10, 70
    Y = lambda mv: top + round((35 - mv) * 1.15)
    for mv in (30, 0, -55, -70):
        d.text((4, Y(mv) - 4), f"{mv:+d}" if mv else "0", font=FONT, fill=INK)
    for x in range(x0, 294, 4):
        d.point((x, Y(-55)), fill=EDGE["blue"])
    d.line((x0, top, x0, Y(-90)), fill=INK)
    d.line((x0, Y(-90), 294, Y(-90)), fill=INK)
    pts = [(62, -70), (70, -55), (84, 30), (88, 30), (104, -55), (112, -80), (126, -82), (160, -70)]
    pts = [(x0, -70)] + [(x + dx, v) for x, v in pts] + [(294, -70)]
    d.line([(x, Y(v)) for x, v in pts], fill=(0xc0, 0x30, 0x40))
    for t, x, y in (("depolarization", 44, Y(12)), ("repolarization", 172, Y(12)), ("threshold", 236, Y(-55) - 10),
                    ("resting potential", 40, Y(-70) + 4), ("hyperpolarization", 196, Y(-82) - 2)):
        d.text((x, y - 3), t.upper(), font=FONT, fill=INK)
    for a, b, t, row in ((70, 104, "absolute refractory", 0), (104, 160, "relative refractory", 1)):
        a, b, y = a + dx, b + dx, Y(-90) + 6 + row * 14
        d.line((a, y, b, y), fill=EDGE["blue"])
        for x in (a, b):
            d.line((x, y - 2, x, y + 2), fill=EDGE["blue"])
        d.text((a - 6 - FONT.getlength(t.upper()), y - 4), t.upper(), font=FONT, fill=INK)
    d.text((4, Y(-90) + 30), "UP: MILLIVOLTS   ACROSS: TIME", font=FONT, fill=INK)
    return credit(im, d, "Drawn after OpenStax Anatomy and Physiology 2e, section 12.4, CC BY 4.0")


def synapse():
    W, H = 232, 190
    im, d = canvas(W, H)
    skin, edge = (0xf2, 0xc9, 0x6a), INK
    d.rectangle((60, 0, 84, 26), fill=skin, outline=edge)                              # axon
    d.ellipse((24, 20, 122, 104), fill=skin, outline=edge)                             # terminal
    d.rectangle((61, 18, 83, 26), fill=skin)
    d.rectangle((8, 128, 140, 162), fill=skin, outline=edge)                           # postsynaptic cell
    for x, y in ((46, 48), (78, 44), (60, 70), (92, 68)):                              # vesicles
        d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=px.BG, outline=edge)
        for dx, dy in ((-3, -2), (3, -1), (0, 4)):
            d.rectangle((x + dx, y + dy, x + dx + 1, y + dy + 1), fill=EDGE["blue"])
    d.arc((58, 90, 90, 112), 0, 180, fill=edge)                                        # one releasing
    for x, y in ((66, 110), (74, 116), (82, 109), (60, 119), (90, 118), (72, 123)):
        d.rectangle((x, y, x + 1, y + 1), fill=EDGE["blue"])
    for x in (40, 66, 92):                                                             # receptors
        d.rectangle((x, 123, x + 4, 133), fill=(0x6a, 0xb8, 0xc0), outline=edge)
        d.rectangle((x + 10, 123, x + 14, 133), fill=(0x6a, 0xb8, 0xc0), outline=edge)
    d.rectangle((102, 84, 112, 94), fill=(0x8a, 0xb0, 0x60), outline=edge)             # reuptake pump
    d.line((116, 118, 110, 99), fill=edge)
    d.polygon([(109, 96), (114, 100), (108, 102)], fill=edge)
    d.line((8, 64, 30, 64), fill=(0xc0, 0x30, 0x40))                                   # calcium in
    d.polygon([(34, 64), (28, 61), (28, 67)], fill=(0xc0, 0x30, 0x40))
    d.text((3, 52), "CA2+", font=FONT, fill=(0xc0, 0x30, 0x40))
    for text, x, y, to in (("presynaptic terminal", 132, 24, (108, 34)), ("synaptic vesicle", 132, 50, (86, 44)),
                           ("reuptake pump", 148, 86, (112, 89)), ("synaptic cleft", 148, 112, (100, 115)),
                           ("receptor", 148, 126, (106, 128)), ("postsynaptic membrane", 132, 172, (118, 140))):
        lines = text.upper().split() if x + FONT.getlength(text.upper()) > W - 2 else [text.upper()]
        d.line((x - 2, y + 3, *to), fill=INK)
        d.rectangle((to[0] - 1, to[1] - 1, to[0], to[1]), fill=INK)
        for i, l in enumerate(lines):
            d.text((x, y - 1 + 8 * i), l, font=FONT, fill=INK)
    return credit(im, d, "Drawn after OpenStax Anatomy and Physiology 2e, section 12.5, CC BY 4.0")


BUILDERS = {"ch12-org-p1": org, "ch12-cell-p1": cell1, "ch12-cell-p2": cell2, "ch13-cn-p1": cn,
            "ch13-cns-p1": cns1, "ch13-cns-p2": cns2, "ch11-thigh-p1": thigh, "ch12-ap-p1": action,
            "ch12-syn-p1": synapse}
