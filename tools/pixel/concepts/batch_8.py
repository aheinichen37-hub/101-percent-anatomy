"""Batch 8 reading pictures: panels cut from OpenStax figures in keep mode (keep_art.py) with the
reading's own terms, plus three idea pictures (myogram, lever classes, muscle names)."""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_concept import canvas, credit, FONT, INK, EDGE, px, _wrap_all
from batch_7 import sheet

OS = "Adapted from OpenStax Anatomy and Physiology 2e, "


def abd():
    return sheet([
        ("Front and side of the trunk", "11.16", (270, 15, 630, 505), 0.45,
         [("linea alba", (325, 262)), ("external oblique", (465, 221))]),
        ("The wall cut in layers", "11.16", (662, 188, 950, 410), 0.75,
         [("external oblique", (927, 205)), ("transversus abdominis", (808, 262)),
          ("internal oblique", (877, 325)), ("rectus abdominis", (718, 345))]),
    ], 1, "fig 11.16")


def arm():
    return sheet([
        ("Arm, front", "11.25", (75, 40, 385, 415), 0.4, [("biceps brachii", (290, 140)), ("brachialis", (325, 360))]),
        ("Arm, back", "11.25", (800, 40, 1135, 415), 0.4, [("triceps brachii", (932, 192))]),
        ("Forearm, palm side", "11.25", (75, 485, 610, 882), 0.32,
         [("brachioradialis", (272, 557)), ("pronator teres", (268, 625))]),
        ("Forearm, back", "11.25", (715, 485, 1135, 870), 0.36, [("anconeus", (1027, 585))]),
        ("Deep, palm side", "11.25", (75, 945, 500, 1340), 0.36,
         [("supinator", (185, 1010)), ("pronator quadratus", (347, 1145))]),
    ], 2, "fig 11.25 (left arm)", margin=70)


def hand():
    return sheet([
        ("Palm side: flexors", "11.25", (75, 485, 610, 882), 0.45,
         [("flexor carpi radialis", (265, 665)), ("palmaris longus", (273, 695)),
          ("flexor carpi ulnaris", (275, 720)), ("flexor digitorum superficialis", (345, 705))]),
        ("Back: extensors", "11.25", (715, 485, 1135, 870), 0.55,
         [("extensor carpi radialis longus", (1010, 549)), ("extensor carpi radialis brevis", (947, 600)),
          ("abductor pollicis longus", (892, 655)), ("extensor pollicis brevis", (873, 678)),
          ("extensor pollicis longus", (880, 691)), ("extensor carpi ulnaris", (948, 670)),
          ("extensor digitorum", (913, 663)), ("extensor digiti minimi", (906, 690))]),
    ], 1, "fig 11.25 (left forearm)", margin=92)


def sh():
    return sheet([
        ("From behind", "11.22", (515, 5, 990, 415), 0.4,
         [("trapezius", (735, 345)), ("rhomboid minor", (820, 240)), ("rhomboid major", (825, 308)),
          ("deltoid", (575, 285))]),
        ("Back of the trunk", "11.23", (485, 20, 850, 420), 0.45, [("latissimus dorsi", (640, 258))]),
        ("Neck, from behind", "11.14", (390, 35, 720, 330), 0.45, [("levator scapulae", (643, 150))]),
        ("Front of the chest", "11.23", (115, 55, 385, 405), 0.45, [("pectoralis major", (225, 81))]),
        ("Rotator cuff, behind", "11.23", (530, 535, 820, 870), 0.5,
         [("supraspinatus", (731, 542)), ("infraspinatus", (781, 608)), ("teres minor", (715, 613)),
          ("teres major", (738, 662))]),
        ("Deep, from the front", "11.23", (115, 1027 - 505, 415, 880), 0.45,
         [("subscapularis", (268, 595)), ("teres major", (279, 640))]),
    ], 2, "figs 11.14, 11.22 and 11.23", margin=66)


def resp():
    return sheet([
        ("Diaphragm, seen from below", "11.17", (105, 35, 665, 560), 0.36,
         [("central tendon", (395, 143)), ("diaphragm", (257, 123))]),
        ("Rib cage", "11.18", (165, 29, 550, 619), 0.36,
         [("internal intercostals", (283, 302)), ("external intercostals", (392, 432))]),
        ("Between two ribs: fibers cross", "11.18", (715, 119, 1120, 539), 0.4,
         [("internal intercostal", (857, 404)), ("external intercostal", (1042, 355))]),
        ("Neck: lifting the upper ribs", "11.14", (40, 20, 340, 330), 0.5,
         [("sternocleidomastoid", (141, 178)), ("scalenes", (170, 233))]),
    ], 2, "figs 11.14, 11.17 and 11.18", margin=100)


def head2():
    return sheet([
        ("Right eye, from the side", "11.9", (95, 105, 440, 345), 0.9,
         [("superior oblique", (250, 182)), ("trochlea (pulley)", (349, 165)), ("superior rectus", (234, 200)),
          ("medial rectus", (220, 232)), ("lateral rectus", (291, 233)), ("inferior rectus", (196, 254)),
          ("inferior oblique", (330, 278))]),
    ], 1, "fig 11.9", margin=78)


def back():
    return sheet([
        ("Deep back muscles", "11.15r", (248, 420, 500, 1030), 0.55,
         [("semispinalis capitis", (385, 478)), ("spinalis", (385, 657)), ("longissimus", (405, 704)),
          ("iliocostalis", (424, 626)), ("multifidus", (362, 800))]),
        ("Neck and upper back", "11.15r", (515, 30, 850, 325), 0.55,
         [("splenius capitis", (720, 113)), ("splenius cervicis", (721, 155))]),
        ("Lower back, from the front", "11.16", (260, 590, 690, 900), 0.45, [("quadratus lumborum", (342, 733))]),
    ], 2, "figs 11.15 and 11.16", margin=70)


def hip():
    return sheet([
        ("Right hip, from behind", "11.29r", (512, 565, 704, 770), 0.95,
         [("gluteus medius (cut)", (650, 600)), ("gluteus minimus", (660, 630)), ("piriformis", (634, 660)),
          ("gluteus maximus (cut)", (588, 701))]),
        ("Right hip, from the front", "11.29r", (115, 20, 225, 330), 0.75,
         [("psoas major", (176, 153)), ("iliacus", (157, 143)), ("tensor fasciae latae", (134, 222))]),
    ], 2, "fig 11.29", margin=66)


def leg():
    return sheet([
        ("Front", "11.32r", (172, 62, 320, 430), 0.6,
         [("tibialis anterior", (243, 157)), ("fibularis longus", (206, 194)), ("extensor digitorum longus", (218, 209)),
          ("fibularis brevis", (215, 281)), ("extensor hallucis longus", (250, 320))]),
        ("Back", "11.32r", (520, 20, 655, 525), 0.55,
         [("gastrocnemius", (583, 146)), ("soleus", (600, 296)), ("calcaneal tendon", (580, 405))]),
        ("Back, deep", "11.32r", (835, 20, 965, 470), 0.55,
         [("popliteus", (884, 147)), ("tibialis posterior", (898, 259))]),
    ], 3, "fig 11.32 (right leg)", margin=58)


def _graph(d, x, y, w, h, pts, title, stims):
    d.line((x, y, x, y + h), fill=INK)
    d.line((x, y + h, x + w, y + h), fill=INK)
    d.line([(x + px_, y + h - py) for px_, py in pts], fill=EDGE["blue"], width=1)
    for s in stims:
        d.line((x + s, y + h + 1, x + s, y + h + 4), fill=INK)
    d.text((x, y - 12), title.upper(), font=FONT, fill=INK)


def _curve(times, peak_add, dur, w, cap):
    """Sum of identical twitches starting at each stimulus, never above cap."""
    out = []
    for t in range(w):
        v = 0.0
        for s in times:
            u = (t - s - 6) / dur
            if 0 < u < 1:
                v += peak_add * (u / 0.35 if u < 0.35 else (1 - u) / 0.65)
        out.append((t, round(min(v, cap))))
    return out


def myogram():
    W, H = 232, 250
    im, d = canvas(W, H)
    _graph(d, 12, 24, 208, 52, _curve([20], 34, 150, 208, 50), "One twitch", [20])
    for x, t in ((12 + 26, "latent"), (12 + 80, "contract"), (12 + 140, "relax")):
        d.text((x, 80), t.upper(), font=FONT, fill=EDGE["blue"])
    for x in (32, 78, 126):
        for y in range(30, 76, 4):
            d.point((x, y), fill=INK)
    _graph(d, 12, 108, 92, 46, _curve([8, 40], 24, 64, 92, 46), "Wave summation", [8, 40])
    _graph(d, 128, 108, 92, 46, _curve(range(4, 88, 17), 20, 44, 92, 44), "Incomplete tetanus", range(4, 88, 17))
    fused = [(0, 0), (8, 0), (20, 20), (32, 34), (44, 41), (56, 44), (92, 44)]
    _graph(d, 12, 182, 92, 46, fused, "Complete tetanus", range(4, 92, 5))
    d.text((128, 188), "UP: TENSION", font=FONT, fill=INK)
    d.text((128, 198), "ACROSS: TIME", font=FONT, fill=INK)
    d.text((128, 208), "TICKS: STIMULI", font=FONT, fill=INK)
    return credit(im, d, "Drawn after OpenStax Anatomy and Physiology 2e, section 10.4, CC BY 4.0")


def levers():
    W, H = 232, 214
    im, d = canvas(W, H)
    rows = [("First class: nodding the head", 116, 40, 196),
            ("Second class: standing on tiptoe", 34, 110, 196),
            ("Third class: biceps curl", 34, 196, 100)]
    for i, (title, f, load, eff) in enumerate(rows):
        y = 6 + i * 68
        d.text((8, y - 1), title.upper(), font=FONT, fill=EDGE["blue"])
        bar = y + 30
        d.rectangle((24, bar - 1, 208, bar + 1), fill=INK)
        d.polygon([(f, bar + 2), (f - 7, bar + 13), (f + 7, bar + 13)], outline=INK, fill=(0x9a, 0xa4, 0xb2))
        d.rectangle((load - 7, bar - 12, load + 7, bar - 2), outline=INK, fill=(0xc8, 0x8a, 0x50))
        up = i != 0                      # first class: both ends press down on a see-saw
        a, b = (bar + 18, bar + 3) if up else (bar - 17, bar - 3)
        d.line((eff, a, eff, b), fill=INK)
        d.polygon([(eff, b), (eff - 3, b + (4 if up else -4)), (eff + 3, b + (4 if up else -4))], fill=INK)
        for x, t, ty in ((load, "load", bar - 22), (f, "fulcrum", bar + 13),
                         (eff, "effort", bar + 18 if up else bar - 27)):
            d.text((min(max(2, x - FONT.getlength(t.upper()) // 2), W - 40), ty), t.upper(), font=FONT, fill=INK)
    return credit(im, d, "Drawn after OpenStax Anatomy and Physiology 2e, section 11.1, CC BY 4.0")


def names():
    W = 232
    rows = [[("gluteus", "buttock"), ("maximus", "largest")],
            [("extensor", "straightens a joint"), ("carpi", "wrist"), ("radialis", "by the radius"), ("longus", "long")],
            [("biceps", "two heads"), ("brachii", "arm")],
            [("external", "outer"), ("oblique", "slanted")]]
    cols = ["blue", "red", "green", "gold"]
    H = 8 + sum(14 * len(r) + 10 for r in rows)
    im, d = canvas(W, H)
    y = 6
    for r in rows:
        for i, (part, meaning) in enumerate(r):
            c = EDGE.get(cols[i], EDGE["blue"])
            d.rectangle((8, y, 86, y + 11), outline=c)
            d.text((12, y), part.upper(), font=FONT, fill=c)
            d.text((94, y), "= " + meaning.upper(), font=FONT, fill=INK)
            y += 14
        y += 5
        d.line((8, y - 3, W - 8, y - 3), fill=(0xc8, 0xc0, 0xb0))
        y += 5
    return credit(im, d, "Drawn after OpenStax Anatomy and Physiology 2e, section 11.2, CC BY 4.0")


def fascicles():
    return sheet([
        ("Parallel (sartorius)", "11.3", (605, 640, 685, 815), 0.6, []),
        ("Fusiform (biceps brachii)", "11.3", (222, 385, 278, 540), 0.7, []),
        ("Convergent (pectoralis major)", "11.3", (625, 190, 765, 320), 0.6, []),
        ("Pennate (rectus femoris)", "11.3", (202, 628, 265, 770), 0.7, []),
        ("Circular (orbicularis oris)", "11.3", (375, 42, 515, 165), 0.65, []),
    ], 3, "fig 11.3")


BUILDERS = {"ch11-int-p1": fascicles, "ch11-abd-p1": abd, "ch11-arm-p1": arm, "ch11-hand-p1": hand, "ch11-sh-p1": sh,
            "ch11-resp-p1": resp, "ch11-head-p2": head2, "ch11-back-p1": back, "ch11-hip-p1": hip,
            "ch11-leg-p1": leg, "ch10-ten-p1": myogram, "ch11-int-p2": levers, "ch11-name-p1": names}
