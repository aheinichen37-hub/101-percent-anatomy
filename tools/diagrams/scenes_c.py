"""Scenes: vessels, digestive system, urinary system, reproductive system, pelvis."""
import math, random
from diagrams.svgdraw import Doc, P, INK, spline, blob, poly


def vessels():
    """An artery (thick muscular wall, round, small lumen) beside a vein (thin wall, wide floppy lumen), both lined
    with endothelium."""
    d = Doc()
    # artery
    d.circle(200, 360, 150, ["artery"], fill="#f0d9c8", stroke=INK, stroke_width=3)
    d.circle(200, 360, 132, ["artery"], fill="#d98a7e", stroke=INK, stroke_width=2)
    for r in range(80, 130, 10):
        d.circle(200, 360, r, ["artery"], stroke="#c06f64", stroke_width=1.5)
    d.circle(200, 360, 74, ["artery"], fill="#e9d3a6", stroke=INK, stroke_width=1.5)
    d.circle(200, 360, 66, ["artery", "endothelium"], fill="#f2b5ae", stroke=INK, stroke_width=1.5)
    d.circle(200, 360, 58, ["artery"], fill="#f8e4e0", stroke="none")
    for x, y in [(190, 340), (215, 375)]:
        d.ellipse(x, y, 13, 9, None, fill=P["rbc"], stroke=INK, stroke_width=1)
    # vein
    outer = [(430, 230), (560, 215), (660, 300), (670, 430), (560, 500), (430, 490), (390, 380)]
    d.shape(outer, ["vein"], fill="#f0d9c8", stroke=INK, stroke_width=3)
    mid = [(440, 245), (558, 232), (646, 305), (654, 425), (556, 484), (440, 476), (404, 380)]
    d.shape(mid, ["vein"], fill="#c9a3c0", stroke=INK, stroke_width=1.5)
    inner = [(452, 258), (556, 248), (632, 310), (640, 418), (552, 470), (450, 462), (418, 380)]
    d.shape(inner, ["vein", "endothelium"], fill="#e8c9e0", stroke=INK, stroke_width=1.5)
    lumen = [(460, 266), (554, 256), (624, 313), (632, 414), (550, 462), (457, 455), (426, 380)]
    d.shape(lumen, ["vein"], fill="#f7eef5", stroke="none")
    for x, y in [(520, 330), (580, 400), (480, 410)]:
        d.ellipse(x, y, 13, 9, None, fill="#a8443d", stroke=INK, stroke_width=1)
    return d


# ---------------------------------------------------------------------------------------------------------
def mouth(stage="mouth"):
    """Head in midline section: mouth, tongue, teeth, salivary glands, pharynx, epiglottis, oesophagus.
    stage: mouth (food ball on the tongue) | swallow (food ball in the pharynx, epiglottis folded down)."""
    d = Doc()
    head = [(140, 120), (300, 40), (470, 50), (580, 150), (610, 300), (590, 380), (560, 470), (520, 560),
            (470, 720), (300, 720), (300, 600), (250, 560), (170, 540), (120, 470), (90, 400), (100, 300)]
    d.shape(head, None, fill=P["skin"], stroke=INK, stroke_width=3)
    # nasal cavity and palate
    d.shape([(110, 290), (330, 270), (430, 300), (420, 320), (130, 320)], None, fill="#fbf0ea", stroke=INK)
    d.path("M130,335 L330,330 C370,332 400,345 420,365", ["palate"], stroke="#e6c8b0", stroke_width=16)
    # oral cavity
    d.path("M110,400 C160,360 330,350 420,380 L420,460 C330,470 200,470 120,440 Z", None, fill="#fbf0ea",
           stroke=INK)
    # teeth + jaw (mastication)
    for k in range(5):
        d.rect(118 + k * 30, 340, 24, 36, ["teeth"], fill="#fbfaf3", stroke=INK, stroke_width=1.8, rx=5)
        d.rect(118 + k * 30, 445, 24, 36, ["teeth"], fill="#fbfaf3", stroke=INK, stroke_width=1.8, rx=5)
    d.path("M120,500 C150,560 260,575 330,560 C360,555 380,520 390,480", ["jaw"], stroke=P["bone"], stroke_width=26)
    d.path("M120,500 C150,560 260,575 330,560 C360,555 380,520 390,480", None, stroke=INK, stroke_width=1.5)
    # tongue
    d.path("M150,440 C170,380 300,365 400,390 C440,410 450,470 430,520 C380,540 250,520 170,480 Z", ["tongue"],
           fill="#e48c8c", stroke=INK, stroke_width=2.5)
    for x, y in [(395, 420), (410, 450), (402, 480)]:
        d.ellipse(x, y, 12, 8, ["lingual"], fill="#f5c3c3", stroke=INK, stroke_width=1.5)
    # salivary glands: parotid (near the ear), submandibular, sublingual
    d.shape(blob(500, 330, 50, 70, 10, 0.12, 1), ["glands"], fill=P["gland"], stroke=INK, stroke_width=2)
    d.path("M455,340 C380,330 300,335 250,370", ["glands"], stroke="#b97895", stroke_width=5)
    d.shape(blob(330, 575, 50, 26, 9, 0.12, 2), ["glands"], fill=P["gland"], stroke=INK, stroke_width=2)
    d.shape(blob(240, 505, 42, 16, 9, 0.12, 3), ["glands"], fill=P["gland"], stroke=INK, stroke_width=2)
    # pharynx, epiglottis, larynx (front), oesophagus (back)
    d.path("M430,300 C470,310 480,400 470,480 L470,720 L520,720 L525,470 C530,380 520,300 480,270 Z", ["pharynx"],
           fill="#f3d6d0", stroke=INK, stroke_width=2)
    if stage == "swallow":
        d.path("M432,500 C450,520 465,520 478,512", None, stroke="#e7b8a0", stroke_width=10)
    else:
        d.path("M440,520 C445,490 450,470 462,455", None, stroke="#e7b8a0", stroke_width=10)
    d.rect(400, 540, 60, 180, None, fill="#e9d2c8", stroke=INK, stroke_width=2)
    for y in range(560, 720, 26):
        d.path(f"M402,{y} L458,{y}", None, stroke="#c9b0a5", stroke_width=5)
    # food ball (bolus)
    if stage == "swallow":
        d.shape(blob(492, 430, 28, 40, 9, 0.1, 4), ["bolus"], fill=P["food"], stroke=INK, stroke_width=2)
        d.path("M500,500 l0,40 M488,528 l12,14 l12,-14", ["bolus"], stroke=INK, stroke_width=4)
    else:
        d.shape(blob(300, 388, 46, 26, 9, 0.1, 4), ["bolus"], fill=P["food"], stroke=INK, stroke_width=2)
    return d


def stomach(variant="normal"):
    """Stomach with the lower oesophagus and the start of the duodenum.
    variant: normal (chyme inside) | ulcer (a crater in the wall) | reflux (acid rising into the oesophagus)."""
    d = Doc()
    d.path("M260,0 L260,180 C262,210 270,230 290,240", None, stroke=INK, stroke_width=3)
    d.path("M320,0 L320,170 C322,200 325,210 340,220", None, stroke=INK, stroke_width=3)
    d.rect(262, 0, 56, 210, None, fill="#f2c9c0", stroke="none")
    outer = "M290,240 C200,280 150,380 180,480 C210,580 330,650 450,620 C520,600 560,560 600,520 L660,540 " \
            "L680,470 L620,450 C600,430 560,420 540,380 C500,300 450,240 400,210 C370,195 340,200 320,215 Z"
    d.path(outer, None, fill="#e7a59b", stroke=INK, stroke_width=3)
    inner = "M300,262 C225,300 185,385 210,470 C240,560 340,615 440,592 C505,575 540,545 580,505 L640,520 L650,486 " \
            "L600,470 C575,450 540,430 520,390 C485,320 440,265 400,240 C370,225 340,230 322,245 Z"
    d.path(inner, None, fill="#f8e6dc", stroke=INK, stroke_width=1.5)
    for y in range(300, 580, 40):
        d.curve([(230, y), (330, y + 20), (450, y + 10), (540, y + 40)], None, stroke="#e9b7ab", stroke_width=5)
    d.path("M270,215 C285,230 300,238 315,236", ["les"], stroke=P["muscle2"], stroke_width=10)
    if variant == "normal":
        d.path("M215,470 C240,560 340,615 440,592 C505,575 540,545 575,505 C520,500 430,480 330,470 C280,465 240,460 "
               "215,470 Z", ["chyme"], fill="#d9b77a", stroke=INK, stroke_width=1.5)
        for x, y in [(300, 520), (380, 540), (450, 520), (340, 570)]:
            d.circle(x, y, 6, ["chyme"], fill="#c59a55", stroke="none")
    if variant == "ulcer":
        d.path("M360,600 C372,548 440,544 452,596 Z", ["ulcer"], fill="#a8443d", stroke=INK, stroke_width=2)
        d.ellipse(406, 590, 40, 16, ["ulcer"], fill="#7d2a26", stroke=INK, stroke_width=1.5)
    if variant == "reflux":
        d.path("M272,236 C275,180 285,120 280,40", ["reflux"], stroke="#cfd65a", stroke_width=22)
        for y in (60, 110, 160):
            d.path(f"M280,{y+30} l0,-26 M270,{y+14} l10,-12 l10,12", ["reflux"], stroke=INK, stroke_width=3)
    return d


def phases():
    """Three panels: head (sight, smell, thought of food), stomach with food, small intestine with chyme."""
    d = Doc()
    boxes = {"cephalic": 20, "gastric": 255, "intestinal": 490}
    for k, x in boxes.items():
        d.rect(x, 120, 210, 480, None, fill="#fbf6f2", stroke=P["gray2"], rx=18)
    x = 20
    d.shape([(x + 40, 280), (x + 60, 180), (x + 120, 160), (x + 180, 200), (x + 185, 300), (x + 160, 380),
             (x + 120, 420), (x + 80, 400), (x + 50, 340)], None, fill=P["skin"], stroke=INK, stroke_width=2.5)
    d.shape([(x + 80, 200), (x + 150, 190), (x + 170, 250), (x + 120, 280), (x + 80, 260)], None, fill="#efd2cf",
            stroke=INK, stroke_width=1.5)
    d.circle(x + 70, 300, 7, None, fill=INK, stroke="none")
    d.path(f"M{x+40},480 C{x+60},470 {x+150},470 {x+170},480 L{x+160},520 L{x+50},520 Z", None, fill="#f3ece0",
           stroke=INK, stroke_width=2)
    d.ellipse(x + 105, 480, 64, 12, None, fill=P["food"], stroke=INK, stroke_width=1.5)
    for k in range(3):
        d.curve([(x + 80 + k * 25, 460), (x + 70 + k * 25, 430), (x + 85 + k * 25, 400)], None, stroke="#b9a99a",
                stroke_width=3)
    x = 255
    d.path(f"M{x+80},150 L{x+80},230 C{x+20},270 {x+10},380 {x+50},450 C{x+100},520 {x+170},500 {x+190},430 "
           f"C{x+200},380 {x+170},300 {x+120},240 L{x+120},150 Z", None, fill="#e7a59b", stroke=INK, stroke_width=2.5)
    d.shape(blob(x + 100, 400, 60, 50, 9, 0.12, 2), None, fill=P["food"], stroke=INK, stroke_width=1.5)
    x = 490
    for k in range(5):
        y = 180 + k * 80
        d.curve([(x + 30, y), (x + 105, y + 30), (x + 180, y)], None, stroke="#e7a59b", stroke_width=34)
        d.curve([(x + 30, y), (x + 105, y + 30), (x + 180, y)], None, stroke="#f5d1c8", stroke_width=20)
    d.shape(blob(x + 105, 290, 22, 12, 8, 0.15, 3), None, fill="#d9b77a", stroke=INK, stroke_width=1.5)
    for k, x in boxes.items():
        d.rect(x, 120, 210, 480, [k], rx=18, tint=True)
    return d


def gastric_gland():
    """A gastric pit and gland: surface mucous cells, mucous neck cells, parietal cells (acid, intrinsic factor),
    chief cells (pepsin), G cells (gastrin, into the blood)."""
    d = Doc()
    d.rect(0, 0, 720, 90, None, fill="#fff8e8", stroke="none")
    d.rect(0, 90, 720, 630, None, fill=P["tissue"], stroke="none")
    d.path("M320,60 L320,700 L400,700 L400,60 Z", None, fill="#fff8e8", stroke="none")
    W = 130
    for side in (-1, 1):
        x_in = 360 + side * 40
        for i, y in enumerate(range(90, 690, 50)):
            x0 = x_in if side > 0 else x_in - W
            zone = "surface" if y < 190 else "neck" if y < 290 else "body" if y < 600 else "base"
            if zone == "surface":
                d.rect(x0, y, W, 50, None, fill="#f4ece0", stroke=INK, stroke_width=1.5)
                d.ellipse(x0 + W / 2, y + 36, 12, 8, None, fill=P["nuc"], stroke="none")
            elif zone == "neck":
                d.rect(x0, y, W, 50, ["mucous_neck"], fill="#e7e0f0", stroke=INK, stroke_width=1.5)
                d.ellipse(x0 + W / 2, y + 28, 12, 9, ["mucous_neck"], fill=P["nuc"], stroke="none")
            elif (i + (side > 0)) % 2 == 0 and zone == "body":
                cx = x0 + W / 2 + side * 10
                d.ellipse(cx, y + 25, 58, 34, ["parietal"], fill="#f4b9b0", stroke=INK, stroke_width=1.8)
                d.circle(cx, y + 25, 12, ["parietal"], fill=P["nuc"], stroke="none")
            else:
                d.rect(x0, y, W, 50, ["chief"], fill="#b9a2d6", stroke=INK, stroke_width=1.5)
                d.ellipse(x0 + W / 2 + side * 35, y + 25, 11, 9, ["chief"], fill=P["nuc"], stroke="none")
                for k in range(6):
                    d.circle(x0 + W / 2 - side * (10 + k * 9), y + 15 + (k % 2) * 18, 5, ["chief"], fill="#6f4e9b",
                             stroke="none")
    # G cells (enteroendocrine) at the base, granules toward the capillary
    for x, y in [(250, 640), (470, 640)]:
        d.path(f"M{x-24},{y-30} L{x+24},{y-30} L{x+30},{y+30} L{x-30},{y+30} Z", ["g_cell"], fill="#f2dc8c",
               stroke=INK, stroke_width=1.8)
        d.circle(x, y - 10, 9, ["g_cell"], fill=P["nuc"], stroke="none")
        for k in range(5):
            d.circle(x - 16 + k * 8, y + 20, 3.5, ["g_cell"], fill="#9a7a1a", stroke="none")
    d.path("M0,700 C200,680 520,720 720,690", None, stroke=P["artery"], stroke_width=24)
    for x in (180, 300, 430, 540):
        d.shape([(x, 674), (x + 11, 686), (x, 698), (x - 11, 686)], ["gastrin"], fill=P["yellow"], stroke=INK,
                stroke_width=1.5, smooth=False)
    # secretions in the pit
    for x, y in [(340, 330), (378, 360), (346, 420), (380, 300), (360, 260), (342, 250), (376, 440)]:
        d.circle(x, y, 6, ["hcl"], fill="#7fc04a", stroke=INK, stroke_width=1)
    for x, y in [(368, 400), (348, 480), (372, 330)]:
        d.path(f"M{x},{y} l-8,-11 M{x},{y} l8,-11 M{x},{y} l0,13", ["if"], stroke="#7a4e2a", stroke_width=4)
    for x, y in [(350, 540), (372, 500), (356, 590), (374, 620)]:
        d.shape(blob(x, y, 10, 7, 6, 0.2, x), ["pepsin"], fill="#6f4e9b", stroke=INK, stroke_width=1)
    return d


def lobule():
    """A liver lobule: hexagon of hepatocyte plates radiating from a central vein, sinusoids between them,
    portal triads (artery, vein, bile duct) at the corners, Kupffer cells in the sinusoids."""
    d = Doc()
    cx, cy, R = 360, 360, 300
    hexp = [(cx + R * math.cos(math.radians(60 * k + 30)), cy + R * math.sin(math.radians(60 * k + 30)))
            for k in range(6)]
    d.shape(hexp, ["lobule"], fill="#f6dcd2", stroke=INK, stroke_width=3, smooth=False)
    for k in range(24):
        a = math.radians(k * 15)
        for j in range(5):
            r = 70 + j * 45
            x, y = cx + r * math.cos(a), cy + r * math.sin(a)
            dist = max(abs(x - cx), abs(y - cy))
            if r > R * 0.84:
                continue
            d.rect(x - 17, y - 11, 34, 22, ["lobule", "hepatocyte"], fill=P["liver"], stroke=INK, stroke_width=1.2,
                   rx=4, transform=f"rotate({k*15} {x:.0f} {y:.0f})")
            d.circle(x, y, 4.5, ["lobule", "hepatocyte"], fill="#4a2a2a", stroke="none")
    for k in range(24):
        a = math.radians(k * 15 + 7.5)
        if k % 5 == 2:
            x, y = cx + 160 * math.cos(a), cy + 160 * math.sin(a)
            d.shape(blob(x, y, 12, 7, 7, 0.2, k, rot=k * 15 + 7.5), ["lobule", "kupffer"], fill="#6c8a4a",
                    stroke=INK, stroke_width=1.2)
    d.circle(cx, cy, 44, ["lobule"], fill="#8a6fae", stroke=INK, stroke_width=2)
    d.circle(cx, cy, 30, ["lobule"], fill="#d9cbe6", stroke="none")
    for x, y in hexp:
        d.circle(x, y, 46, ["triad"], fill="#f2e7da", stroke=INK, stroke_width=2)
        d.circle(x - 16, y - 8, 10, ["triad"], fill=P["artery"], stroke=INK, stroke_width=1.2)
        d.circle(x + 12, y - 6, 15, ["triad"], fill=P["vein"], stroke=INK, stroke_width=1.2)
        d.circle(x, y + 20, 9, ["triad"], fill=P["bile"], stroke=INK, stroke_width=1.2)
    return d


def biliary(variant="normal"):
    """Liver, gallbladder, bile ducts, pancreas and duodenum (front view, schematic).
    variant: normal | stones | secretin | cck"""
    d = Doc()
    d.shape([(60, 120), (400, 60), (660, 100), (640, 200), (480, 260), (300, 280), (120, 250)], None,
            fill=P["liver"], stroke=INK, stroke_width=3)
    G = P["bile"]
    # ducts
    d.path("M260,250 L300,300 M380,250 L330,300", ["bile"], stroke=G, stroke_width=12)
    d.path("M315,300 L315,520", ["bile"], stroke=G, stroke_width=14)
    d.path("M315,360 C280,350 250,330 230,300", ["bile"], stroke=G, stroke_width=11)
    d.path("M230,300 C180,280 150,330 170,380 C190,420 240,410 250,360 C255,330 245,310 230,300 Z", ["bile", "gb"],
           fill=G, stroke=INK, stroke_width=2.5)
    if variant == "stones":
        for x, y, r in [(188, 362, 17), (216, 384, 14), (206, 338, 12), (232, 356, 10)]:
            d.circle(x, y, r, ["stones"], fill="#6b5a3a", stroke=INK, stroke_width=1.5)
    # duodenum (C loop) and pancreas
    d.path("M260,460 C200,480 190,640 300,660 C380,670 420,640 440,600", None, stroke="#e7a59b", stroke_width=60)
    d.path("M260,460 C200,480 190,640 300,660 C380,670 420,640 440,600", None, stroke="#f6d7cf", stroke_width=40)
    d.shape([(300, 540), (380, 500), (520, 470), (640, 440), (660, 480), (540, 520), (400, 560), (320, 580)], None,
            fill="#f1c9a0", stroke=INK, stroke_width=2.5)
    d.path("M650,462 C520,490 420,520 330,540", ["panc_duct"], stroke="#f6ecc0", stroke_width=10)
    d.path("M650,462 C520,490 420,520 330,540", None, stroke=INK, stroke_width=1)
    d.path("M315,520 L322,540", ["bile"], stroke=G, stroke_width=12)
    d.circle(318, 548, 14, ["ampulla"], fill="#d6b56a", stroke=INK, stroke_width=2)
    if variant == "secretin":
        d.path("M240,610 C330,620 450,560 520,500", ["hormone"], stroke="#d8b62e", stroke_width=7,
               stroke_dasharray="14,10")
        for x, y in [(285, 612), (360, 600), (430, 565), (500, 515)]:
            d.shape([(x, y - 15), (x + 15, y), (x, y + 15), (x - 15, y)], ["hormone"], fill=P["yellow"], stroke=INK,
                    stroke_width=2, smooth=False)
    if variant == "cck":
        d.path("M250,600 C210,540 190,480 200,420", ["hormone"], stroke="#d8b62e", stroke_width=7,
               stroke_dasharray="14,10")
        for x, y in [(240, 580), (213, 515), (200, 455)]:
            d.circle(x, y, 13, ["hormone"], fill=P["yellow"], stroke=INK, stroke_width=2)
    return d


def acinus():
    """A pancreatic acinus: wedge-shaped acinar cells full of enzyme granules around a tiny duct."""
    d = Doc()
    d.rect(0, 0, 720, 720, None, fill="#fbeee6", stroke="none")
    cx, cy = 360, 360
    for k in range(9):
        a0, a1 = 2 * math.pi * k / 9, 2 * math.pi * (k + 1) / 9
        pts = [(cx + 40 * math.cos(a0), cy + 40 * math.sin(a0)), (cx + 230 * math.cos(a0), cy + 230 * math.sin(a0)),
               (cx + 240 * math.cos((a0 + a1) / 2), cy + 240 * math.sin((a0 + a1) / 2)),
               (cx + 230 * math.cos(a1), cy + 230 * math.sin(a1)), (cx + 40 * math.cos(a1), cy + 40 * math.sin(a1))]
        d.shape(pts, ["acinar"], fill="#d9a2c4", stroke=INK, stroke_width=2, smooth=False)
        am = (a0 + a1) / 2
        d.circle(cx + 170 * math.cos(am), cy + 170 * math.sin(am), 22, ["acinar"], fill=P["nuc"], stroke="none")
        for j in range(6):
            r = 70 + (j % 3) * 22
            a = am + (j // 3 - 0.5) * 0.18
            d.circle(cx + r * math.cos(a), cy + r * math.sin(a), 8, ["acinar"], fill="#f0d36c", stroke=INK,
                     stroke_width=1)
    d.circle(cx, cy, 40, None, fill="#fff8e6", stroke=INK, stroke_width=2)
    d.path("M360,400 L360,720", None, stroke="#fff8e6", stroke_width=40)
    d.path("M340,410 L340,720 M380,410 L380,720", None, stroke=INK, stroke_width=2)
    return d


def emulsify():
    """Bile salts break one large fat drop into many small ones, each coated with bile salts."""
    d = Doc()
    d.rect(0, 0, 720, 720, None, fill="#fbf4e6", stroke="none")
    d.circle(170, 360, 120, None, fill=P["fat"], stroke=INK, stroke_width=3)
    d.path("M320,360 L400,360 M380,340 L404,360 L380,380", None, stroke=INK, stroke_width=6)
    rnd = random.Random(3)
    for x, y in [(500, 200), (620, 250), (520, 330), (640, 380), (480, 460), (600, 500), (540, 600), (660, 620)]:
        r = rnd.uniform(34, 44)
        d.circle(x, y, r, None, fill=P["fat"], stroke=INK, stroke_width=2)
        for k in range(10):
            a = 2 * math.pi * k / 10
            px, py = x + (r + 5) * math.cos(a), y + (r + 5) * math.sin(a)
            d.line([(px, py), (x + (r + 16) * math.cos(a), y + (r + 16) * math.sin(a))], ["salts"], stroke=P["bile"],
                   stroke_width=4)
            d.circle(px, py, 4, ["salts"], fill="#5f8a2a", stroke="none")
    return d


def cirrhosis():
    """A smooth, healthy liver (left) beside a shrunken, lumpy, scarred liver (right)."""
    d = Doc()
    d.shape([(30, 260), (180, 200), (330, 230), (330, 330), (230, 420), (80, 400)], None, fill=P["liver"],
            stroke=INK, stroke_width=3)
    d.shape([(400, 290), (530, 250), (650, 280), (650, 350), (560, 420), (430, 400)], ["cirrhosis"], fill="#b07a4e",
            stroke=INK, stroke_width=3)
    rnd = random.Random(4)
    for i in range(26):
        x, y = rnd.uniform(430, 640), rnd.uniform(280, 400)
        d.circle(x, y, rnd.uniform(8, 14), ["cirrhosis"], fill="#c8955c", stroke="#7a5030", stroke_width=1.5)
    return d


def colon():
    """Large intestine from the front: the end of the ileum joins the caecum at the ileocaecal valve; colon with
    gut bacteria; formed faeces in the descending and sigmoid colon."""
    d = Doc()
    W, Wi = "#e7a59b", "#f8e1d8"
    path = "M220,600 L200,240 C200,180 240,160 300,160 L470,160 C530,160 560,190 560,240 L560,520 C560,600 470,620 " \
           "420,600 C380,585 380,640 400,700"
    d.path(path, None, stroke=W, stroke_width=86)
    d.path(path, None, stroke=Wi, stroke_width=64)
    d.path("M190,620 C160,650 150,690 170,710", None, stroke=W, stroke_width=22)
    # ileum entering the caecum
    d.path("M40,520 C100,540 150,560 190,560", ["ileum"], stroke=W, stroke_width=46)
    d.path("M40,520 C100,540 150,560 196,560", ["ileum"], stroke=Wi, stroke_width=28)
    d.path("M198,540 L214,556 L198,574", ["valve"], fill="none", stroke=INK, stroke_width=8)
    rnd = random.Random(5)
    for i in range(70):
        t = rnd.random()
        seg = rnd.choice([(210, 250, 230, 560), (260, 190, 520, 190), (535, 230, 545, 500)])
        x = seg[0] + (seg[2] - seg[0]) * t + rnd.uniform(-14, 14)
        y = seg[1] + (seg[3] - seg[1]) * t + rnd.uniform(-14, 14)
        d.ellipse(x, y, 6, 3, ["bacteria"], fill="#6b8f3a", stroke="none", rot=rnd.uniform(0, 180))
    for x, y in [(548, 330), (546, 420), (540, 500), (500, 590), (420, 600), (392, 650)]:
        d.shape(blob(x, y, 22, 18, 8, 0.2, x), ["feces"], fill="#7a5530", stroke=INK, stroke_width=1.5)
    return d


# ---------------------------------------------------------------------------------------------------------
def urine_bars():
    """Four jars of a day's urine: a normal amount, a lot, very little, none (left to right)."""
    d = Doc()
    levels = {"normal": 0.45, "poly": 0.95, "oligo": 0.12, "anuria": 0.0}
    for i, (k, lv) in enumerate(levels.items()):
        x = 40 + i * 170
        top, bot = 180, 600
        if lv:
            d.rect(x + 6, bot - (bot - top - 6) * lv, 128, (bot - top - 6) * lv, None, fill="#f3dc6a", stroke="none")
        d.path(f"M{x},{top} L{x},{bot} C{x},{bot+10} {x+140},{bot+10} {x+140},{bot} L{x+140},{top}", None,
               stroke=INK, stroke_width=3)
        for j in range(1, 6):
            y = bot - (bot - top) * j / 6
            d.path(f"M{x+110},{y:.0f} L{x+136},{y:.0f}", None, stroke=INK, stroke_width=2)
        d.rect(x - 14, top - 20, 168, 470, [k], rx=16, tint=True)
    return d


def micturition():
    """Bladder squeezing (detrusor) with both sphincters open and urine flowing down the urethra."""
    d = Doc()
    d.path("M200,90 C220,140 250,180 280,210 M520,90 C500,140 470,180 440,210", None, stroke="#e6c35c",
           stroke_width=16)
    d.path("M260,200 C200,260 190,400 260,470 C300,505 330,520 340,540 L380,540 C390,520 420,505 460,470 "
           "C530,400 520,260 460,200 C420,170 300,170 260,200 Z", ["bladder"], fill="#d98a7e", stroke=INK,
           stroke_width=3)
    d.path("M282,222 C232,272 226,392 282,450 C316,482 340,500 350,520 L370,520 C380,500 404,482 438,450 "
           "C494,392 488,272 438,222 C404,196 316,196 282,222 Z", ["bladder"], fill="#f5e38a", stroke=INK,
           stroke_width=1.5)
    for a in (150, 210, 330, 30):
        r = math.radians(a)
        x, y = 360 + 210 * math.cos(r), 340 + 190 * math.sin(r)
        d.path(f"M{x:.0f},{y:.0f} L{360 + 165*math.cos(r):.0f},{340 + 150*math.sin(r):.0f}", ["bladder"],
               stroke=INK, stroke_width=5)
    d.path("M340,540 L340,700 M380,540 L380,700", None, stroke=INK, stroke_width=3)
    d.rect(343, 540, 34, 170, ["bladder"], fill="#f5e38a", stroke="none")
    for y in (560, 620):
        d.path(f"M320,{y} L338,{y} M382,{y} L400,{y}", None, stroke=P["muscle2"], stroke_width=10)
    return d


def nephron():
    """Two nephrons sharing a collecting duct (middle): a cortical nephron (left, short loop) and a juxtamedullary
    nephron (right, corpuscle near the medulla, long loop). Cortex above the dashed line, medulla below."""
    d = Doc()
    d.rect(0, 0, 720, 330, None, fill="#f7e4de", stroke="none")
    d.rect(0, 330, 720, 390, None, fill="#efd2cf", stroke="none")
    d.path("M0,330 L720,330", None, stroke="#a88", stroke_width=2, stroke_dasharray="10,8")
    T = 17
    TUB, DES, ASC, DCT = "#e0b48c", "#ecd0aa", "#d9ad72", "#c3a2d6"
    # capillaries behind the tubules
    for k in range(6):
        y = 205 + k * 18
        d.curve([(120, y), (170, y - 12), (220, y + 10), (300, y - 6)], ["ptc"], stroke=P["artery"], stroke_width=4)
    for x in (392, 525):
        pass
    d.path("M528,330 L528,684 C528,712 392,712 392,684 L392,330", ["vr"], fill="none", stroke=P["artery"],
           stroke_width=6)
    d.path("M360,40 L360,715", ["cd"], stroke="#e8d27a", stroke_width=24)

    def corpuscle(cx, cy, tag):
        d.path(f"M{cx-95},{cy-45} L{cx-34},{cy-14}", None, stroke=P["artery"], stroke_width=12)
        d.circle(cx, cy, 40, [tag, "corpuscle", "capsule"], fill="#f2e7c8", stroke=INK, stroke_width=3)
        d.shape(blob(cx, cy, 26, 24, 10, 0.1, cx), [tag, "corpuscle", "glom"], fill="#d9655a", stroke=INK,
                stroke_width=2)
        for k in range(5):
            a = 2 * math.pi * k / 5
            d.circle(cx + 12 * math.cos(a), cy + 12 * math.sin(a), 5.5, [tag, "corpuscle", "glom"], fill="#e9897f",
                     stroke=INK, stroke_width=1)

    # cortical nephron (left)
    c = ["cortical"]
    corpuscle(110, 150, "cortical")
    d.curve([(140, 175), (180, 205), (160, 240), (205, 250), (235, 220), (250, 250)], c + ["pct"], stroke=TUB,
            stroke_width=T)
    d.path("M250,250 L250,430", c + ["loop", "desc"], stroke=DES, stroke_width=T - 4)
    d.path("M250,430 C250,470 300,470 300,430", c + ["loop"], fill="none", stroke=DES, stroke_width=T - 4)
    d.path("M300,430 L300,150", c + ["loop", "asc"], stroke=ASC, stroke_width=T - 2)
    d.curve([(300, 150), (250, 100), (160, 112), (210, 70), (290, 80), (350, 92)], c + ["dct"], stroke=DCT,
            stroke_width=T)
    # juxtamedullary nephron (right)
    j = ["jm"]
    corpuscle(615, 290, "jm")
    d.ellipse(560, 258, 18, 12, ["jga"], fill="#f2c94c", stroke=INK, stroke_width=2, rot=25)
    d.curve([(585, 310), (545, 330), (565, 280), (510, 300), (500, 340)], j + ["pct"], stroke=TUB, stroke_width=T)
    d.path("M500,340 L500,670", j + ["loop", "desc"], stroke=DES, stroke_width=T - 4)
    d.path("M500,670 C500,705 420,705 420,670", j + ["loop"], fill="none", stroke=DES, stroke_width=T - 4)
    d.path("M420,670 L420,250", j + ["loop", "asc"], stroke=ASC, stroke_width=T - 2)
    d.curve([(420, 250), (470, 220), (548, 250), (490, 175), (430, 190), (372, 175)], j + ["dct"], stroke=DCT,
            stroke_width=T)
    return d


# ---------------------------------------------------------------------------------------------------------
def vulva():
    """External female genitalia, schematic outline: mons pubis, labia majora and minora, clitoris, urethral and
    vaginal openings."""
    d = Doc()
    d.path("M150,80 C250,40 470,40 570,80 C600,200 560,300 470,340 L250,340 C160,300 120,200 150,80 Z", ["vulva"],
           fill="#f0cdb8", stroke=INK, stroke_width=2.5)
    d.path("M360,250 C280,260 230,360 250,480 C270,600 330,660 360,670 C390,660 450,600 470,480 "
           "C490,360 440,260 360,250 Z", ["vulva"], fill="#ecbba7", stroke=INK, stroke_width=2.5)
    d.path("M360,300 C315,315 295,380 300,470 C305,560 340,610 360,620 C380,610 415,560 420,470 "
           "C425,380 405,315 360,300 Z", ["vulva"], fill="#e7a395", stroke=INK, stroke_width=2)
    d.ellipse(360, 330, 12, 16, ["vulva"], fill="#d98a86", stroke=INK, stroke_width=1.5)
    d.ellipse(360, 420, 6, 8, ["vulva"], fill="#8f4f4f", stroke="none")
    d.ellipse(360, 520, 26, 46, ["vulva"], fill="#a85c5c", stroke=INK, stroke_width=1.5)
    d.path("M200,700 C260,690 300,700 340,720 M520,700 C460,690 420,700 380,720", None, stroke=INK, stroke_width=2)
    return d


def breast():
    """Breast in side section: lobes of glandular tissue with ducts running to the nipple, fat around them,
    pectoral muscle and ribs behind."""
    d = Doc()
    d.rect(0, 0, 160, 720, None, fill=P["bone"], stroke="none")
    for y in range(60, 720, 120):
        d.ellipse(80, y, 60, 34, None, fill="#ebe4cf", stroke=INK, stroke_width=2)
    d.rect(160, 0, 70, 720, None, fill=P["muscle"], stroke=INK, stroke_width=2)
    d.path("M230,80 C400,120 560,250 600,360 C610,400 630,410 640,420 C630,430 610,440 600,480 C560,600 400,660 "
           "230,700 Z", None, fill=P["fat"], stroke=INK, stroke_width=3)
    for k, (y0, ang) in enumerate([(200, -30), (300, -14), (420, 0), (540, 14), (620, 28)]):
        ex, ey = 610, 420
        d.curve([(290, y0), (450, (y0 + ey) / 2), (ex, ey)], ["glands"], stroke="#d98aa6", stroke_width=8)
        for j in range(7):
            a = math.radians(ang + (j - 3) * 14)
            d.circle(290 - 10 + 50 * math.cos(math.pi + a) * 0.7, y0 + 50 * math.sin(math.pi + a), 15, ["glands"],
                     fill="#e9a9c0", stroke=INK, stroke_width=1.5)
    d.ellipse(640, 420, 14, 22, None, fill="#c98a7a", stroke=INK, stroke_width=2)
    return d


def ectopic():
    """Uterus, uterine tubes and ovaries (front section); an embryo implanted in a uterine tube."""
    d = Doc()
    d.path("M260,220 C260,160 460,160 460,220 L440,430 C430,480 410,500 380,520 L380,600 L340,600 L340,520 "
           "C310,500 290,480 280,430 Z", None, fill=P["muscle"], stroke=INK, stroke_width=3)
    d.path("M300,230 C300,210 420,210 420,230 L400,410 C390,440 370,450 360,460 C350,450 330,440 320,410 Z", None,
           fill="#f7d8d2", stroke=INK, stroke_width=1.5)
    for s in (-1, 1):
        d.curve([(360 + s * 90, 220), (360 + s * 170, 180), (360 + s * 250, 220), (360 + s * 290, 300)], None,
                stroke="#e7a59b", stroke_width=26)
        d.curve([(360 + s * 90, 220), (360 + s * 170, 180), (360 + s * 250, 220), (360 + s * 290, 300)], None,
                stroke="#f7d8d2", stroke_width=10)
        for k in range(5):
            a = math.radians(70 + k * 15)
            d.line([(360 + s * 290, 300), (360 + s * (290 + 30 * math.cos(a)), 300 + 30 * math.sin(a))], None,
                   stroke="#e7a59b", stroke_width=7)
        d.ellipse(360 + s * 240, 330, 44, 28, None, fill="#efd2b8", stroke=INK, stroke_width=2)
    d.circle(360 + 175, 186, 24, ["embryo"], fill="#d4a3c8", stroke=INK, stroke_width=2)
    d.circle(360 + 175, 186, 10, ["embryo"], fill="#9b6b9b", stroke="none")
    return d


def gonads():
    """Left: uterus with tubes and ovaries. Right: a testis with its epididymis. Ovaries and testes are gonads."""
    d = Doc()
    d.path("M120,260 C120,210 260,210 260,260 L245,400 C240,430 220,450 190,455 C160,450 140,430 135,400 Z", None,
           fill=P["muscle"], stroke=INK, stroke_width=2.5)
    for s in (-1, 1):
        d.curve([(190 + s * 60, 250), (190 + s * 110, 220), (190 + s * 150, 260)], None, stroke="#e7a59b",
                stroke_width=16)
        d.ellipse(190 + s * 130, 300, 30, 20, ["gonad"], fill="#efd2b8", stroke=INK, stroke_width=2)
    d.ellipse(520, 400, 90, 120, ["gonad"], fill="#eedcd0", stroke=INK, stroke_width=3)
    d.path("M600,320 C650,330 660,420 630,500 C620,520 600,520 600,500", None, stroke="#d9a7a0", stroke_width=26)
    d.path("M640,320 C650,250 640,180 620,120", None, stroke="#d9a7a0", stroke_width=12)
    return d


def testis():
    """Testis cut lengthwise: lobules packed with coiled seminiferous tubules, epididymis on the back, ductus
    deferens leaving upward."""
    d = Doc()
    d.ellipse(330, 400, 210, 270, None, fill="#f1e2d6", stroke=INK, stroke_width=4)
    for k in range(7):
        a = math.radians(-150 + k * 40)
        d.path(f"M500,330 L{330 + 205 * math.cos(a):.0f},{400 + 265 * math.sin(a):.0f}", None, stroke="#c9a89a",
               stroke_width=3)
    rnd = random.Random(6)
    for i in range(36):
        a, r = rnd.uniform(0, 2 * math.pi), rnd.uniform(0.2, 0.85)
        x, y = 330 + 190 * r * math.cos(a), 400 + 240 * r * math.sin(a)
        pts = [(x + rnd.uniform(-30, 30), y + rnd.uniform(-30, 30)) for _ in range(5)]
        d.curve(pts, ["tubules"], stroke="#e3a5a0", stroke_width=9)
    d.path("M560,200 C640,230 650,420 620,560 C610,620 560,650 520,640", None, stroke="#d9a7a0", stroke_width=40)
    d.path("M600,190 C620,140 610,80 590,20", None, stroke="#d9a7a0", stroke_width=14)
    return d


def tubule_section():
    """Seminiferous tubules in cross section; Leydig (interstitial) cells in the spaces between them."""
    d = Doc()
    d.rect(0, 0, 720, 720, None, fill="#f6e6e6", stroke="none")
    for cx, cy in [(180, 180), (520, 170), (170, 540), (530, 540)]:
        d.circle(cx, cy, 150, ["tubule"], fill="#e7b8c8", stroke=INK, stroke_width=3)
        d.circle(cx, cy, 52, None, fill="#fff6f4", stroke=INK, stroke_width=1.5)
        rnd = random.Random(cx + cy)
        for i in range(60):
            a, r = rnd.uniform(0, 2 * math.pi), rnd.uniform(62, 140)
            d.circle(cx + r * math.cos(a), cy + r * math.sin(a), 7, ["tubule"], fill="#8e5fa3", stroke="none")
    for x, y in [(350, 350), (380, 330), (330, 380), (365, 395), (350, 60), (60, 360), (690, 360), (360, 680)]:
        d.shape(blob(x, y, 20, 16, 8, 0.15, x + y), ["leydig"], fill="#f0c66a", stroke=INK, stroke_width=1.6)
        d.circle(x, y, 6, ["leydig"], fill=P["nuc"], stroke="none")
    return d


def male_tract(variant="normal"):
    """Male reproductive tract from the side (schematic): testis and epididymis in the scrotum, ductus deferens
    rising in the spermatic cord, over the bladder to the seminal vesicle and prostate, then the urethra.
    variant: normal | vasectomy (a short cut-out piece of each ductus) | semen (fluid in the urethra)."""
    d = Doc()
    d.ellipse(330, 200, 110, 95, None, fill="#f2d88a", stroke=INK, stroke_width=3)
    d.ellipse(430, 330, 32, 50, None, fill=P["gland"], stroke=INK, stroke_width=2, rot=-20)
    d.circle(350, 360, 50, None, fill="#e3b8a0", stroke=INK, stroke_width=2.5)
    d.path("M340,410 C330,460 300,500 250,520 C190,545 140,560 90,600", None, stroke="#e9c9b8", stroke_width=40)
    d.path("M340,410 C330,460 300,500 250,520 C190,545 140,560 90,600", ["semen"] if variant == "semen" else None,
           stroke="#f8f3e6" if variant == "semen" else "#f6e4dc", stroke_width=12)
    d.ellipse(280, 600, 90, 75, None, fill=P["skin"], stroke=INK, stroke_width=2.5)
    d.ellipse(270, 610, 48, 60, None, fill="#eedcd0", stroke=INK, stroke_width=2.5)
    d.path("M310,570 C330,600 330,650 300,670", None, stroke="#d9a7a0", stroke_width=20)
    # spermatic cord sheath around the duct between scrotum and abdomen
    d.path("M330,540 C350,480 400,440 445,400", ["cord"], stroke="#e8d7c4", stroke_width=40)
    # ductus deferens: up from the epididymis in the cord, over the bladder
    if variant == "vasectomy":
        d.curve([(318, 560), (330, 530)], None, stroke="#d9a7a0", stroke_width=10)
        d.curve([(350, 470), (420, 420), (470, 300), (430, 230), (420, 300), (400, 340)], None, stroke="#d9a7a0",
                stroke_width=10)
        d.circle(340, 500, 30, ["cut"], fill="none", stroke=INK, stroke_width=4, stroke_dasharray="6,5")
        d.path("M322,528 L338,536 M344,464 L360,472", ["cut"], stroke=INK, stroke_width=6)
    else:
        d.curve([(318, 560), (340, 500), (380, 450), (420, 420), (470, 300), (430, 230), (420, 300), (400, 340)],
                ["cord_duct"], stroke="#d9a7a0", stroke_width=10)
    return d


def pelvis_compare():
    """Male pelvis (left: narrow, heart-shaped inlet, narrow pubic arch) and female pelvis (right: wide, oval
    inlet, wide pubic arch), from the front, schematic."""
    d = Doc()
    for x0, k in ((30, "male"), (380, "female")):
        f = k == "female"
        cx = x0 + 155
        wing = 150 if f else 125
        for s in (-1, 1):
            d.path(f"M{cx + s*30},{250} C{cx + s*(wing-20)},{150 if f else 130} {cx + s*wing},{230} "
                   f"{cx + s*(wing-10)},{330} C{cx + s*(wing-40)},{400} {cx + s*90},{430} {cx + s*(30 if f else 22)},{470}",
                   None, fill=P["bone"], stroke=INK, stroke_width=2.5)
        d.path(f"M{cx-38},{240} L{cx+38},{240} L{cx+20},{360} L{cx},{380} L{cx-20},{360} Z", None, fill=P["bone2"],
               stroke=INK, stroke_width=2)
        if f:
            d.ellipse(cx, 330, 110, 75, None, fill="#fff", stroke=INK, stroke_width=3)
        else:
            d.path(f"M{cx},{280} C{cx+60},{240} {cx+95},{300} {cx+80},{340} C{cx+60},{390} {cx+20},{420} {cx},{430} "
                   f"C{cx-20},{420} {cx-60},{390} {cx-80},{340} C{cx-95},{300} {cx-60},{240} {cx},{280} Z", None,
                   fill="#fff", stroke=INK, stroke_width=3)
        arch = 70 if f else 36
        d.path(f"M{cx-arch-40},{470} L{cx-8},{470} L{cx-arch*0.3},{520} M{cx+arch+40},{470} L{cx+8},{470} "
               f"L{cx+arch*0.3},{520}", None, stroke=INK, stroke_width=3)
        d.path(f"M{cx-arch},{560} L{cx},{480} L{cx+arch},{560}", None, stroke=INK, stroke_width=3)
        d.rect(x0, 110, 310, 490, [k], rx=18, tint=True)
    return d
