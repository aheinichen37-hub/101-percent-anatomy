"""Scenes: nervous system, senses, heart and vessels, blood, lymph, airways."""
import math, random
from diagrams.svgdraw import Doc, P, INK, spline, blob, poly


def neuron():
    """A multipolar neuron: dendrites, cell body, axon hillock, initial segment, myelinated axon, terminals."""
    d = Doc()
    R = ["neuron"]
    rnd = random.Random(1)
    cx, cy = 170, 300
    for k in range(7):
        a = math.radians(100 + k * 30)
        x1, y1 = cx + 150 * math.cos(a), cy + 150 * math.sin(a)
        d.curve([(cx, cy), (cx + 80 * math.cos(a + 0.2), cy + 80 * math.sin(a + 0.2)), (x1, y1)], R,
                stroke="#c9a0c9", stroke_width=14)
        for b in (-0.5, 0.5):
            d.line([(x1, y1), (x1 + 55 * math.cos(a + b), y1 + 55 * math.sin(a + b))], R, stroke="#c9a0c9",
                   stroke_width=6)
    d.shape(blob(cx, cy, 70, 62, 9, 0.12, 2), R, fill="#e3c3e3", stroke=INK, stroke_width=2.5)
    d.circle(cx - 8, cy - 4, 26, R, fill=P["nuc"], stroke=INK, stroke_width=1.5)
    d.circle(cx - 4, cy - 8, 7, R, fill="#4d2d5d", stroke="none")
    # hillock + initial segment + axon
    d.path(f"M{cx+60},{cy-26} C{cx+90},{cy-10} {cx+100},{cy-6} {cx+120},{cy-6} L{cx+120},{cy+6} "
           f"C{cx+100},{cy+6} {cx+90},{cy+10} {cx+60},{cy+26} Z", R + ["hillock"], fill="#e3c3e3", stroke=INK,
           stroke_width=2)
    d.rect(cx + 118, cy - 7, 52, 14, R + ["initial"], fill="#d7a9d7", stroke=INK, stroke_width=2)
    d.path(f"M{cx+170},{cy} C350,300 450,330 560,330 C600,330 620,320 640,300", R + ["axon"], stroke="#c9a0c9",
           stroke_width=10)
    for k in range(4):
        x = 360 + k * 70
        y = 300 + (x - 340) * 0.12
        d.rect(x, y - 15, 58, 30, R + ["myelin"], fill="#f7f0dc", stroke=INK, stroke_width=2, rx=14)
    for b in (-40, 0, 40):
        d.curve([(640, 300), (670, 300 + b * 0.5), (690, 300 + b)], R, stroke="#c9a0c9", stroke_width=6)
        d.circle(694, 300 + b, 11, R + ["terminal"], fill="#e3c3e3", stroke=INK, stroke_width=1.8)
    return d


def glia():
    """CNS neuroglia: an astrocyte with end-feet on a capillary, a microglial cell, ependymal cells lining a
    ventricle (top), an oligodendrocyte wrapping axons, a neuron."""
    d = Doc()
    d.rect(0, 0, 720, 720, fill="#fbf2f4", stroke="none")
    # ventricle + ependymal lining (cilia into the CSF)
    d.rect(0, 0, 720, 70, None, fill="#eef6f7", stroke="none")
    for i in range(12):
        x = i * 60
        d.rect(x, 70, 60, 62, ["ependymal"], fill="#f0d3a8", stroke=INK, stroke_width=1.8)
        d.circle(x + 30, 104, 10, ["ependymal"], fill=P["nuc"], stroke="none")
        for c in range(5):
            d.path(f"M{x+8+c*11},70 l0,-16", ["ependymal"], stroke=INK, stroke_width=2)
    # capillary
    d.path("M0,520 C200,480 400,560 720,500", ["capillary", "bbb"], stroke=P["artery"], stroke_width=70)
    d.path("M0,520 C200,480 400,560 720,500", None, stroke="#f3b9b1", stroke_width=48)
    for x in (80, 220, 360, 500, 640):
        d.circle(x, 520 + 10 * math.sin(x), 13, None, fill=P["rbc"], stroke=INK, stroke_width=1.2)
    # astrocyte with end-feet
    ax, ay = 300, 330
    for tx in (190, 260, 330, 400):
        ty = 470 + (tx - 300) * 0.05
        d.curve([(ax, ay), ((ax + tx) / 2 + 10, (ay + ty) / 2), (tx, ty)], ["astrocyte"], stroke="#e7b75c",
                stroke_width=9)
        d.ellipse(tx, ty + 6, 26, 10, ["astrocyte", "bbb"], fill="#efc56c", stroke=INK, stroke_width=1.5)
    for a in (200, 240, 300, 330):
        r = math.radians(a)
        d.line([(ax, ay), (ax + 110 * math.cos(r), ay + 110 * math.sin(r))], ["astrocyte"], stroke="#e7b75c",
               stroke_width=8)
    d.circle(ax, ay, 34, ["astrocyte"], fill="#efc56c", stroke=INK, stroke_width=2)
    d.circle(ax, ay, 13, ["astrocyte"], fill=P["nuc"], stroke="none")
    # microglia: small, spiny
    mx, my = 590, 330
    for a in range(0, 360, 45):
        r = math.radians(a + 10)
        d.curve([(mx, my), (mx + 30 * math.cos(r) + 6, my + 30 * math.sin(r)), (mx + 54 * math.cos(r), my + 54 * math.sin(r))],
                ["microglia"], stroke="#8fb36a", stroke_width=4)
    d.ellipse(mx, my, 22, 14, ["microglia"], fill="#a9cc7f", stroke=INK, stroke_width=1.8)
    d.ellipse(mx, my, 11, 7, ["microglia"], fill=P["nuc"], stroke="none")
    # oligodendrocyte wrapping two axons
    ox, oy = 120, 230
    d.line([(0, 300), (720, 260)], None, stroke="#c9a0c9", stroke_width=8)
    d.line([(0, 200), (430, 180)], None, stroke="#c9a0c9", stroke_width=8)
    d.rect(40, 184, 70, 30, None, fill="#e6e0f3", stroke=INK, stroke_width=1.5, rx=14)
    d.rect(150, 280, 70, 30, None, fill="#e6e0f3", stroke=INK, stroke_width=1.5, rx=14)
    d.line([(ox, oy), (80, 205)], None, stroke="#b9acd9", stroke_width=6)
    d.line([(ox, oy), (180, 290)], None, stroke="#b9acd9", stroke_width=6)
    d.circle(ox, oy, 22, None, fill="#d9cfee", stroke=INK, stroke_width=1.8)
    # neuron body
    d.shape(blob(480, 210, 48, 40, 9, 0.1, 3), None, fill="#e3c3e3", stroke=INK, stroke_width=2)
    d.circle(476, 208, 16, None, fill=P["nuc"], stroke="none")
    return d


def cord_section():
    """Spinal cord in cross section inside its vertebra: grey matter horns, white matter, roots, ganglion,
    spinal nerve, meninges and the epidural space. Dorsal (back) is at the top."""
    d = Doc()
    # vertebral arch + body outline (bone)
    d.path("M150,140 C200,30 520,30 570,140 L600,330 C600,400 540,430 500,430 L220,430 C180,430 120,400 120,330 Z",
           None, fill=P["bone"], stroke=INK, stroke_width=3)
    d.ellipse(360, 560, 200, 120, None, fill=P["bone"], stroke=INK, stroke_width=3)
    # canal: epidural space (fat), dura, subarachnoid
    d.ellipse(360, 285, 175, 140, ["epidural"], fill=P["fat"], stroke=INK, stroke_width=2)
    d.ellipse(360, 285, 150, 118, ["dura"], fill="#e9d0c6", stroke=INK, stroke_width=2)
    d.ellipse(360, 285, 140, 110, None, fill="#eef4f5", stroke=INK, stroke_width=1.2)
    # roots, ganglia, spinal nerves both sides
    for s in (-1, 1):
        d.curve([(360 + s * 70, 230), (360 + s * 150, 250), (360 + s * 210, 290)], ["dorsal_root"],
                stroke=P["nerve"], stroke_width=14)
        d.curve([(360 + s * 70, 330), (360 + s * 150, 330), (360 + s * 215, 318)], ["ventral_root"],
                stroke="#e4b84a", stroke_width=14)
        d.ellipse(360 + s * 205, 288, 36, 24, ["drg"], fill="#f3d978", stroke=INK, stroke_width=2,
                  rot=s * 20)
        d.curve([(360 + s * 230, 305), (360 + s * 290, 330), (360 + s * 340, 380)], ["spinal_nerve"],
                stroke=P["nerve"], stroke_width=22)
    # cord: white matter, grey H
    d.ellipse(360, 285, 110, 82, ["cord", "white"], fill="#f8f4ea", stroke=INK, stroke_width=2.5)
    d.path("M360,250 C330,220 300,205 290,215 C285,235 320,250 330,265 C305,290 270,315 285,345 "
           "C305,350 330,320 350,300 L370,300 C390,320 415,350 435,345 C450,315 415,290 390,265 "
           "C400,250 435,235 430,215 C420,205 390,220 360,250 Z", ["cord", "grey"], fill="#c9b3a4", stroke=INK,
           stroke_width=2)
    for s in (-1, 1):   # dorsal horns (top) and ventral horns (bottom), as their own regions
        d.path(f"M{360+s*10},252 C{360+s*30},228 {360+s*60},207 {360+s*70},215 C{360+s*75},235 {360+s*40},250 "
               f"{360+s*30},265 Z", ["cord", "dorsal_horn"], fill="#c9b3a4", stroke=INK, stroke_width=1.5)
        d.path(f"M{360+s*30},266 C{360+s*55},290 {360+s*90},315 {360+s*75},345 C{360+s*55},350 {360+s*30},320 "
               f"{360+s*12},300 Z", ["cord", "ventral_horn"], fill="#c9b3a4", stroke=INK, stroke_width=1.5)
    d.circle(360, 285, 5, ["cord"], fill="#eef4f5", stroke=INK, stroke_width=1)
    return d


def nerve_section():
    """A peripheral nerve in cross section: epineurium round the whole, fascicles in perineurium, axons in
    endoneurium."""
    d = Doc()
    d.circle(360, 360, 300, ["epineurium"], fill="#f2e2d4", stroke=INK, stroke_width=3)
    d.circle(360, 360, 284, None, fill="#f8efe6", stroke="none")
    for x, y, r in [(250, 260, 95), (470, 270, 90), (260, 470, 85), (470, 470, 100), (365, 365, 55)]:
        d.circle(x, y, r + 9, ["perineurium"], fill="#e7c9b6", stroke=INK, stroke_width=2)
        d.circle(x, y, r, ["endoneurium"], fill="#fbf3e6", stroke=INK, stroke_width=1)
        rnd = random.Random(x)
        pts = []
        for i in range(200):
            a, rr = rnd.uniform(0, 2 * math.pi), r * math.sqrt(rnd.random()) * 0.86
            px, py = x + rr * math.cos(a), y + rr * math.sin(a)
            if all((px - qx) ** 2 + (py - qy) ** 2 > 22 ** 2 for qx, qy in pts):
                pts.append((px, py))
        for px, py in pts:
            d.circle(px, py, 9, None, fill="#f7f0dc", stroke="#8f7a6a", stroke_width=1.5)
            d.circle(px, py, 4, None, fill=P["nerve"], stroke="none")
    for x, y in [(370, 175), (150, 360), (560, 380)]:
        d.circle(x, y, 14, None, fill=P["artery"], stroke=INK, stroke_width=1.5)
    return d


def spine31():
    """The spinal cord and its 31 pairs of spinal nerves, seen from behind (schematic)."""
    d = Doc()
    d.ellipse(360, 40, 70, 34, None, fill="#e9d4c8", stroke=INK)
    d.path("M350,60 L350,520 C352,560 358,580 360,600 C362,580 368,560 370,520 L370,60 Z", None, fill="#f3e9da",
           stroke=INK, stroke_width=2)
    y = 75
    groups = [8, 12, 5, 5, 1]
    gap = [14, 17, 22, 18, 16]
    for g, n in enumerate(groups):
        for i in range(n):
            ln = [110, 150, 160, 140, 70][g]
            drop = [10, 40, 120, 150, 120][g]
            for s in (-1, 1):
                d.curve([(360 + s * 10, y), (360 + s * ln * 0.5, y + drop * 0.6), (360 + s * ln, y + drop)],
                        ["nerves"], stroke=P["nerve"], stroke_width=5)
            y += gap[g]
    return d


def cranial_nerves():
    """Underside of the brain with the 12 pairs of cranial nerves leaving it (schematic)."""
    d = Doc()
    d.shape([(360, 40), (520, 70), (610, 190), (620, 330), (560, 420), (470, 450), (360, 440), (250, 450),
             (160, 420), (100, 330), (110, 190), (200, 70)], None, fill="#efd2cf", stroke=INK, stroke_width=3)
    d.shape([(250, 470), (360, 440), (470, 470), (560, 560), (500, 680), (360, 700), (220, 680), (160, 560)], None,
            fill="#e8c4c4", stroke=INK, stroke_width=2.5)
    d.path("M320,330 C315,420 325,520 335,700 L385,700 C395,520 405,420 400,330 Z", None, fill="#e3b9b5",
           stroke=INK, stroke_width=2.5)
    pairs = [(150, 30, 120), (250, 40, 110), (320, 60, 90), (340, 60, 70), (380, 110, 85), (420, 50, 60),
             (440, 80, 60), (455, 110, 70), (490, 60, 70), (510, 70, 75), (540, 40, 80), (570, 30, 80)]
    for i, (y, x0, ln) in enumerate(pairs):
        for s in (-1, 1):
            x = 360 + s * x0
            d.curve([(x, y), (x + s * ln * 0.6, y + 10), (x + s * ln, y + 26)], ["cn"], stroke=P["nerve"],
                    stroke_width=8)
    return d


def willis():
    """The arterial circle at the base of the brain (schematic), with the arteries feeding it."""
    d = Doc()
    d.shape([(360, 40), (540, 80), (640, 220), (650, 420), (560, 560), (360, 620), (160, 560), (70, 420), (80, 220),
             (180, 80)], None, fill="#f5e4e2", stroke=P["gray2"], stroke_width=2)
    A = P["artery"]
    ring = [(330, 220), (390, 220), (430, 260), (450, 330), (420, 390), (300, 390), (270, 330), (290, 260)]
    d.shape(ring, ["circle"], stroke=A, stroke_width=14, smooth=True)
    for s in (-1, 1):
        d.curve([(360 + s * 35, 225), (360 + s * 50, 160), (360 + s * 70, 90)], None, stroke=A, stroke_width=12)
        d.curve([(360 + s * 85, 300), (360 + s * 170, 280), (360 + s * 260, 240)], None, stroke=A, stroke_width=14)
        d.curve([(360 + s * 75, 380), (360 + s * 160, 430), (360 + s * 230, 500)], None, stroke=A, stroke_width=12)
        d.curve([(360 + s * 88, 300), (360 + s * 110, 330), (360 + s * 130, 360)], None, stroke=A, stroke_width=16)
        d.curve([(360 + s * 18, 560), (360 + s * 30, 640), (360 + s * 40, 715)], None, stroke=A, stroke_width=12)
    d.path("M360,392 L360,560", None, stroke=A, stroke_width=18)
    return d


def stroke_brain():
    """Brain from the side: an artery blocked by a clot and the patch of brain it no longer feeds."""
    d = Doc()
    brain = [(140, 330), (170, 200), (280, 120), (430, 110), (560, 170), (620, 280), (600, 400), (520, 450),
             (420, 470), (320, 470), (230, 440)]
    d.shape(brain, None, fill="#efd2cf", stroke=INK, stroke_width=3)
    d.shape([(500, 450), (600, 420), (630, 480), (580, 540), (500, 520)], None, fill="#e8c4c4", stroke=INK)
    d.path("M440,460 C450,520 455,600 460,700 L500,700 C495,600 490,520 480,450 Z", None, fill="#e3b9b5", stroke=INK)
    rnd = random.Random(3)
    for i in range(10):
        x = 190 + i * 42
        d.curve([(x, 150 + rnd.uniform(0, 40)), (x + 20, 260), (x - 10, 390 + rnd.uniform(0, 40))], None,
                stroke="#d4a9a6", stroke_width=3)
    d.shape([(250, 190), (360, 160), (420, 230), (380, 320), (270, 310)], ["infarct"], fill="#b98a88", stroke=INK,
            stroke_width=2)
    A = P["artery"]
    d.curve([(470, 420), (420, 360), (340, 300), (300, 230)], None, stroke=A, stroke_width=10)
    d.curve([(470, 420), (420, 380), (360, 380)], None, stroke=A, stroke_width=8)
    d.circle(390, 335, 15, ["clot"], fill="#6b2a2a", stroke=INK, stroke_width=1.5)
    return d


def ecg(kind="normal"):
    """ECG strip on grid paper. kind: normal | arrhythmia | block | vfib | defib | prepotential"""
    d = Doc()
    d.rect(0, 140, 720, 440, None, fill=P["paper"], stroke="none")
    for x in range(0, 721, 24):
        d.path(f"M{x},140 L{x},580", None, stroke=P["grid"], stroke_width=2 if x % 120 == 0 else 1)
    for y in range(140, 581, 24):
        d.path(f"M0,{y} L720,{y}", None, stroke=P["grid"], stroke_width=2 if (y - 140) % 120 == 0 else 1)
    base = 380

    def beat(x0, p=True, qrs=True, w=1.0):
        pts = [(x0, base)]
        if p:
            pts += [(x0 + 14 * w, base - 22), (x0 + 28 * w, base)]
        if qrs:
            pts += [(x0 + 40 * w, base), (x0 + 46 * w, base + 18), (x0 + 54 * w, base - 160), (x0 + 62 * w, base + 34),
                    (x0 + 70 * w, base), (x0 + 96 * w, base), (x0 + 112 * w, base - 40), (x0 + 128 * w, base)]
        else:
            pts += [(x0 + 60 * w, base)]
        return pts
    trace, hl = [], []
    if kind in ("normal", "block", "arrhythmia"):
        xs = {"normal": [20, 190, 360, 530], "arrhythmia": [20, 120, 330, 420, 610],
              "block": [20, 190, 360, 530]}[kind]
        for i, x in enumerate(xs):
            qrs = not (kind == "block" and i == 2)
            seg = beat(x, qrs=qrs)
            if trace:
                trace.append((x, base))
            trace += seg
            if kind == "block" and i == 2:
                hl = seg
        trace.append((720, base))
        if kind == "arrhythmia":
            hl = None
    elif kind in ("vfib", "defib"):
        rnd = random.Random(4)
        end = 720 if kind == "vfib" else 300
        x = 0
        trace = [(0, base)]
        while x < end:
            x += rnd.uniform(14, 26)
            trace.append((x, base + rnd.uniform(-70, 70)))
        if kind == "defib":
            hl = [(300, base), (300, 160), (318, 560), (322, base), (340, base)]
            trace += hl
            trace += beat(400)[1:] + [(540, base)] + beat(560)[1:] + [(720, base)]
    elif kind == "prepotential":
        # pacemaker cell potential: slow rise (prepotential) to threshold, fast upstroke, repolarisation
        trace, hls = [], []
        x = 20
        for i in range(3):
            pre = [(x, 470), (x + 60, 445), (x + 110, 410)]
            up = [(x + 130, 250), (x + 160, 270), (x + 200, 400), (x + 220, 470)]
            trace += pre + up
            hls.append(pre)
            x += 220
        d.path("M0,410 L720,410", None, stroke="#a99", stroke_width=2, stroke_dasharray="8,6")
        d.line(trace, None, stroke=P["ecg"], stroke_width=4)
        for seg in hls:
            d.line(seg, ["pre"], stroke=P["ecg"], stroke_width=4)
        return d
    d.line(trace, ["trace"], stroke=P["ecg"], stroke_width=4)
    if hl:
        d.line(hl, ["event"], stroke=P["ecg"], stroke_width=4)
    if kind == "block":
        d.rect(372, 180, 150, 330, ["event"], rx=14, tint=True)
    if kind == "arrhythmia":
        d.line(trace, ["event"], stroke=P["ecg"], stroke_width=4)
    if kind == "vfib":
        d.line(trace, ["event"], stroke=P["ecg"], stroke_width=4)
    return d


def heart4(fetal=False):
    """Four-chamber heart in section (schematic). fetal: an opening in the wall between the atria."""
    d = Doc()
    d.shape([(360, 120), (480, 110), (590, 200), (610, 330), (560, 470), (440, 600), (360, 650), (260, 580),
             (140, 450), (110, 300), (160, 170), (250, 110)], None, fill=P["muscle"], stroke=INK, stroke_width=3)
    d.shape([(160, 200), (240, 150), (340, 160), (340, 290), (180, 300)], ["ra"], fill="#f3c4bb", stroke=INK)
    d.shape([(380, 160), (480, 150), (560, 210), (550, 300), (380, 290)], ["la"], fill="#f3c4bb", stroke=INK)
    d.shape([(170, 330), (340, 320), (345, 560), (250, 500)], ["rv"], fill="#f3c4bb", stroke=INK)
    d.shape([(380, 320), (560, 330), (520, 470), (380, 600)], ["lv"], fill="#f3c4bb", stroke=INK)
    if fetal:
        d.ellipse(360, 230, 22, 28, ["fo"], fill="#f3c4bb", stroke=INK, stroke_width=2)
        d.path("M342,212 C352,224 352,236 340,250", None, stroke=INK, stroke_width=2)
    for x in (300, 420):
        d.path(f"M{x-20},310 l20,22 l20,-22", None, stroke="#efe3d0", stroke_width=5)
    d.path("M280,120 C280,60 330,30 380,40 C420,48 440,80 440,120", None, stroke=P["artery"], stroke_width=30)
    return d


def circulation():
    """The two circuits: heart in the middle, lungs above (pulmonary circuit), body below (systemic circuit)."""
    d = Doc()
    d.shape(blob(360, 110, 170, 70, 10, 0.06, 1), None, fill=P["lung"], stroke=INK, stroke_width=2.5)
    d.rect(150, 520, 420, 160, None, fill=P["skin"], rx=40, stroke=INK, stroke_width=2.5)
    for x in range(200, 540, 40):
        d.path(f"M{x},560 C{x+10},600 {x+30},620 {x+20},650", None, stroke="#c97f7f", stroke_width=3)
    for x in range(240, 500, 40):
        d.path(f"M{x},100 C{x+10},120 {x+20},90 {x+30},110", None, stroke="#c97f7f", stroke_width=3)
    # heart
    d.shape([(360, 260), (430, 250), (470, 320), (430, 400), (360, 440), (290, 400), (250, 320), (290, 250)], None,
            fill=P["muscle"], stroke=INK, stroke_width=3)
    d.path("M360,262 L360,438", None, stroke=INK, stroke_width=3)
    V, A = P["vein"], P["artery"]
    # pulmonary circuit: right heart -> lungs -> left heart
    d.path("M320,265 C300,200 260,170 230,140", ["pulm"], stroke=V, stroke_width=22)
    d.path("M490,140 C460,170 420,200 400,265", ["pulm"], stroke=A, stroke_width=22)
    # systemic circuit: left heart -> body -> right heart
    d.path("M430,390 C520,440 560,480 520,530", ["sys"], stroke=A, stroke_width=24)
    d.path("M200,530 C160,480 200,440 290,390", ["sys"], stroke=V, stroke_width=24)
    for x0, y0, x1, y1 in [(240, 150, 225, 135), (395, 250, 400, 265), (515, 520, 520, 530), (280, 395, 290, 390)]:
        pass
    return d


def muscle_pump():
    """A leg vein between calf muscles: contracting muscles squeeze the vein, valves keep blood moving up."""
    d = Doc()
    d.rect(0, 0, 720, 720, None, fill="#fbeeee", stroke="none")
    for s in (-1, 1):
        d.shape([(360 + s * 70, 90), (360 + s * 200, 120), (360 + s * 235, 360), (360 + s * 195, 600),
                 (360 + s * 70, 630), (360 + s * 45, 360)], ["muscle"], fill=P["muscle"], stroke=INK, stroke_width=3)
        for k in range(5):
            d.curve([(360 + s * 75, 140 + k * 100), (360 + s * 150, 170 + k * 95), (360 + s * 200, 200 + k * 90)],
                    ["muscle"], stroke=P["muscle2"], stroke_width=3)
    d.path("M330,0 L330,250 C315,320 315,400 330,470 L330,720 L390,720 L390,470 C405,400 405,320 390,250 L390,0 Z",
           ["vein"], fill=P["vein"], stroke=INK, stroke_width=2.5)
    for y in (180, 560):
        d.path(f"M332,{y+30} L360,{y} M388,{y+30} L360,{y}", None, stroke="#efe3f3", stroke_width=6)
    for y in (330, 410):
        d.path(f"M300,{y} l25,0 M420,{y} l-25,0", ["arrows"], stroke=INK, stroke_width=4)
    d.path("M360,140 l0,-60 M345,95 l15,-15 l15,15", None, stroke="#fff", stroke_width=5)
    return d


def varicose():
    """Lower leg from behind: a normal vein beside a twisted, bulging (varicose) vein; one valve section."""
    d = Doc()
    d.path("M250,0 C230,200 220,420 240,600 C245,660 260,700 280,720 L440,720 C460,700 475,660 480,600 "
           "C500,420 490,200 470,0 Z", None, fill=P["skin"], stroke=INK, stroke_width=3)
    d.path("M420,0 C430,200 420,400 420,720", None, stroke=P["vein"], stroke_width=12)
    pts = [(310, 0), (300, 80), (330, 140), (285, 210), (325, 280), (280, 350), (320, 420), (290, 500), (310, 600),
           (300, 720)]
    d.curve(pts, ["varicose"], stroke=P["vein"], stroke_width=26)
    for x, y in [(330, 140), (285, 210), (325, 280), (280, 350)]:
        d.circle(x, y, 22, ["varicose"], fill=P["vein"], stroke=INK, stroke_width=1.5)
    return d


def diapedesis():
    """A white blood cell squeezing out between the cells of a capillary wall into the tissue."""
    d = Doc()
    d.rect(0, 0, 720, 330, None, fill="#f6c6c0", stroke="none")
    d.rect(0, 410, 720, 310, None, fill="#fbf0ec", stroke="none")
    for x in range(0, 720, 120):
        if x == 360:
            continue
        d.rect(x, 330, 116 if x != 240 else 110, 80, None, fill="#e9b3ad", stroke=INK, stroke_width=2, rx=10)
        d.ellipse(x + 58, 370, 26, 10, None, fill=P["nuc"], stroke="none")
    for x, y in [(80, 150), (200, 220), (520, 140), (640, 230), (330, 90)]:
        d.ellipse(x, y, 34, 22, None, fill=P["rbc"], stroke=INK, stroke_width=1.5)
    # cell going through the gap: top part in vessel, waist in the wall, bottom part in tissue
    d.path("M330,250 C300,240 290,300 340,330 C350,350 350,390 345,412 C300,430 290,500 360,520 C440,520 450,440 "
           "385,412 C380,390 378,350 388,330 C440,300 420,240 390,250 C370,230 350,230 330,250 Z", ["wbc"],
           fill="#efe1f1", stroke=INK, stroke_width=2.5)
    for x, y in [(350, 280), (372, 290), (360, 470), (382, 480)]:
        d.circle(x, y, 9, ["wbc"], fill=P["nuc"], stroke="none")
    return d


def tpo():
    """Thrombopoietin: made by the liver, carried in the blood to the bone marrow, where megakaryocytes respond
    by releasing platelets."""
    d = Doc()
    d.shape([(80, 150), (300, 110), (340, 170), (300, 260), (140, 290), (60, 230)], None, fill=P["liver"],
            stroke=INK, stroke_width=3)
    d.path("M300,200 C430,200 470,240 470,320", None, stroke=P["artery"], stroke_width=36)
    d.path("M300,200 C430,200 470,240 470,320", None, stroke="#f3b9b1", stroke_width=22)
    for t in (0.15, 0.4, 0.65, 0.9):
        x = 300 + 170 * t
        y = 200 + 120 * t * t
        d.shape([(x, y - 11), (x + 10, y), (x, y + 11), (x - 10, y)], ["tpo"], fill=P["yellow"], stroke=INK,
                stroke_width=1.8, smooth=False)
    # marrow + megakaryocyte shedding platelets
    d.rect(330, 340, 360, 340, None, fill="#f3d0c4", rx=30, stroke=INK, stroke_width=3)
    d.shape(blob(470, 480, 90, 80, 12, 0.1, 5), None, fill="#e4c3ea", stroke=INK, stroke_width=2.5)
    d.path("M430,460 c20,-30 60,-20 60,10 c20,-20 50,0 30,30 c10,30 -40,40 -60,20 c-30,10 -50,-30 -30,-60 Z", None,
           fill=P["nuc"], stroke="none")
    for i, (x, y) in enumerate([(580, 520), (610, 470), (600, 580), (640, 540), (560, 620)]):
        d.shape(blob(x, y, 9, 7, 6, 0.2, i), None, fill="#a77bb6", stroke=INK, stroke_width=1.2)
    for x, y in [(380, 400), (420, 380)]:
        d.shape([(x, y - 11), (x + 10, y), (x, y + 11), (x - 10, y)], ["tpo"], fill=P["yellow"], stroke=INK,
                stroke_width=1.8, smooth=False)
    return d


def lymph_cap():
    """Tissue with a blood capillary and a blind-ended lymphatic capillary; fluid that enters it is lymph."""
    d = Doc()
    d.rect(0, 0, 720, 720, None, fill="#fbf0ec", stroke="none")
    rnd = random.Random(2)
    for i in range(12):
        x, y = rnd.uniform(40, 680), rnd.uniform(40, 680)
        d.shape(blob(x, y, 34, 26, 8, 0.12, i), None, fill="#f3d6cf", stroke="#c9a59b", stroke_width=1.5)
    d.path("M0,170 C200,130 400,230 720,170", None, stroke=P["artery"], stroke_width=50)
    d.path("M0,170 C200,130 400,230 720,170", None, stroke="#f3b9b1", stroke_width=32)
    # lymphatic capillary, blind end at left, open overlapping flaps
    d.path("M150,420 C150,370 220,360 300,370 C420,385 560,370 720,380 L720,500 C560,500 420,490 300,500 "
           "C220,510 150,480 150,420 Z", None, fill=P["lymph"], stroke=INK, stroke_width=3)
    d.path("M170,420 C170,392 220,388 300,394 C420,405 560,396 720,402 L720,478 C560,476 420,468 300,476 "
           "C220,482 170,460 170,420 Z", ["lymph"], fill="#eaf6e5", stroke="none")
    for x in range(200, 700, 50):
        d.circle(x + 10, 440 + 8 * math.sin(x), 5, ["lymph"], fill="#cfe9c8", stroke="none")
    return d


def lymph_trunks():
    """Lymphatic drainage of the trunk: lumbar and intestinal trunks into the cisterna chyli, which continues
    up as the thoracic duct to the left subclavian vein (schematic)."""
    d = Doc()
    d.path("M140,90 C260,120 420,120 600,90", None, stroke=P["vein"], stroke_width=26)
    d.path("M360,40 L360,180", None, stroke=P["vein"], stroke_width=24)
    G = P["lymph"]
    d.path("M372,520 C380,420 350,300 370,200 C380,160 410,120 470,100", ["duct"], stroke=G, stroke_width=12)
    d.ellipse(372, 540, 30, 55, ["cisterna"], fill=G, stroke=INK, stroke_width=2.5)
    for s in (-1, 1):
        d.curve([(372 + s * 20, 585), (372 + s * 80, 650), (372 + s * 140, 710)], None, stroke=G, stroke_width=10)
    d.curve([(380, 540), (470, 560), (560, 600)], None, stroke=G, stroke_width=9)
    for x, y in [(260, 400), (480, 380), (300, 250), (450, 260), (230, 650), (520, 650), (560, 600)]:
        d.ellipse(x, y, 16, 11, None, fill="#b5dcae", stroke=INK, stroke_width=1.5)
    return d


def lymphoid_body():
    """Body outline with the lymphoid organs: thymus and red bone marrow (primary); lymph nodes, spleen,
    tonsils (secondary)."""
    d = Doc()
    body = [(330, 30), (390, 30), (410, 90), (395, 120), (470, 150), (520, 250), (530, 400), (500, 410),
            (470, 260), (460, 420), (450, 700), (380, 700), (365, 470), (355, 470), (340, 700), (270, 700),
            (260, 420), (250, 260), (220, 410), (190, 400), (200, 250), (250, 150), (325, 120), (310, 90)]
    d.shape(body, None, fill=P["skin"], stroke=INK, stroke_width=3, smooth=False)
    # bones with marrow: femurs, humeri, sternum, pelvis (simplified)
    for x0, y0, x1, y1 in [(290, 470, 310, 650), (430, 470, 410, 650), (230, 180, 205, 330), (490, 180, 515, 330)]:
        d.line([(x0, y0), (x1, y1)], None, stroke=P["bone"], stroke_width=22)
        d.line([(x0, y0), (x1, y1)], ["marrow", "primary"], stroke="#d75a4d", stroke_width=10)
    d.shape([(300, 400), (420, 400), (410, 450), (310, 450)], ["marrow", "primary"], fill="#d75a4d", stroke=INK,
            stroke_width=2)
    d.shape([(345, 150), (375, 150), (385, 200), (360, 215), (335, 200)], ["thymus", "primary"], fill="#e9a9c0",
            stroke=INK, stroke_width=2)
    d.ellipse(440, 300, 26, 16, ["spleen", "secondary"], fill="#9a4e6a", stroke=INK, stroke_width=2, rot=-30)
    for x, y in [(335, 100), (385, 100)]:
        d.circle(x, y, 8, ["tonsil", "secondary"], fill="#e9a9c0", stroke=INK, stroke_width=1.5)
    for x, y in [(320, 125), (400, 125), (265, 175), (455, 175), (330, 455), (390, 455), (340, 330), (380, 340),
                 (240, 370), (480, 370)]:
        d.ellipse(x, y, 10, 7, ["nodes", "secondary"], fill="#8fc98a", stroke=INK, stroke_width=1.5)
    return d


def airway():
    """Airway tree (schematic): trachea, bronchi, bronchioles to terminal bronchioles (conducting zone), then
    respiratory bronchioles, alveolar ducts and sacs (respiratory zone)."""
    d = Doc()
    C = "#e8c2b4"
    d.path("M360,0 L360,170", ["conducting", "trachea"], stroke=C, stroke_width=50)
    for k in range(9):
        d.path(f"M335,{20+k*17} L385,{20+k*17}", ["conducting", "trachea"], stroke="#f6e6dc", stroke_width=6)
    d.path("M360,170 L230,280 M360,170 L490,280", ["conducting", "bronchi"], stroke=C, stroke_width=34)
    ends = []
    for s in (-1, 1):
        x0, y0 = 360 + s * 130, 280
        for t in (-1, 1):
            x1, y1 = x0 + t * 60 + s * 20, y0 + 110
            d.path(f"M{x0},{y0} L{x1},{y1}", ["conducting", "bronchi"], stroke=C, stroke_width=20)
            for u in (-1, 1):
                x2, y2 = x1 + u * 32, y1 + 95
                d.path(f"M{x1},{y1} L{x2},{y2}", ["conducting", "bronchiole"], stroke=C, stroke_width=11)
                ends.append((x2, y2))
    for x2, y2 in ends:
        x3, y3 = x2, y2 + 70
        d.path(f"M{x2},{y2} L{x3},{y3}", ["respiratory"], stroke="#e7b3b0", stroke_width=8)
        for v in (-1, 0, 1):
            d.circle(x3 + v * 22, y3 + 30 - abs(v) * 10, 15, ["respiratory"], fill="#f2cfcc", stroke=INK,
                     stroke_width=1.5)
        for k in (0.35, 0.7):
            d.circle(x2 + 8, y2 + 70 * k, 6, ["respiratory"], fill="#f2cfcc", stroke=INK, stroke_width=1.2)
    return d


def alveolus():
    """Alveoli in section: thin wall cells, a capillary, a macrophage, and the thin film of surfactant lining
    the air side."""
    d = Doc()
    d.rect(0, 0, 720, 720, None, fill="#f1c9c4", stroke="none")
    for cx, cy, r in [(250, 260, 190), (540, 470, 160), (190, 590, 110)]:
        d.circle(cx, cy, r, None, fill="#fffaf7", stroke=INK, stroke_width=3)
        d.circle(cx, cy, r - 10, ["surfactant"], stroke="#e6cf6a", stroke_width=9)
    d.circle(450, 200, 40, None, fill=P["artery"], stroke=INK, stroke_width=2)
    d.circle(450, 200, 14, None, fill=P["rbc"], stroke="none")
    d.ellipse(260, 330, 34, 26, None, fill="#e4cfa8", stroke=INK, stroke_width=1.8)
    d.circle(260, 330, 10, None, fill=P["nuc"], stroke="none")
    return d


def taste_foods():
    """Five tastes as five foods (no words): sweet candy, sour lemon, salt, bitter coffee, savoury broth."""
    d = Doc()
    pos = {"sweet": (130, 200), "sour": (360, 200), "salty": (590, 200), "bitter": (240, 500), "umami": (480, 500)}
    x, y = pos["sweet"]
    d.ellipse(x, y, 60, 40, ["sweet"], fill="#e96b9a", stroke=INK, stroke_width=2.5)
    d.path(f"M{x-60},{y} l-40,-30 l0,60 Z M{x+60},{y} l40,-30 l0,60 Z", ["sweet"], fill="#e96b9a", stroke=INK,
           stroke_width=2.5)
    x, y = pos["sour"]
    d.ellipse(x, y, 85, 60, ["sour"], fill="#f4dd4f", stroke=INK, stroke_width=2.5)
    d.ellipse(x, y, 60, 40, ["sour"], fill="#fbf0a0", stroke="#e0c43a", stroke_width=2)
    for a in range(0, 360, 45):
        r = math.radians(a)
        d.line([(x, y), (x + 55 * math.cos(r), y + 36 * math.sin(r))], ["sour"], stroke="#e0c43a", stroke_width=2)
    x, y = pos["salty"]
    d.path(f"M{x-40},{y+80} L{x-50},{y-20} C{x-50},{y-80} {x+50},{y-80} {x+50},{y-20} L{x+40},{y+80} Z", ["salty"],
           fill="#f1f1f1", stroke=INK, stroke_width=2.5)
    for dx in (-20, 0, 20):
        d.circle(x + dx, y - 50, 4, ["salty"], fill=INK, stroke="none")
    x, y = pos["bitter"]
    d.path(f"M{x-70},{y-50} L{x+70},{y-50} L{x+55},{y+60} C{x+50},{y+80} {x-50},{y+80} {x-55},{y+60} Z",
           ["bitter"], fill="#f7f1e8", stroke=INK, stroke_width=2.5)
    d.path(f"M{x+70},{y-25} C{x+115},{y-25} {x+115},{y+35} {x+62},{y+30}", ["bitter"], stroke=INK, stroke_width=8)
    d.ellipse(x, y - 50, 70, 14, ["bitter"], fill="#5b3a26", stroke=INK, stroke_width=2)
    x, y = pos["umami"]
    d.path(f"M{x-110},{y-30} L{x+110},{y-30} C{x+100},{y+70} {x-100},{y+70} {x-110},{y-30} Z", ["umami"],
           fill="#f3ece0", stroke=INK, stroke_width=2.5)
    d.ellipse(x, y - 30, 110, 22, ["umami"], fill="#c98d4a", stroke=INK, stroke_width=2)
    for dx, dy in [(-50, -32), (10, -26), (55, -34)]:
        d.ellipse(x + dx, y + dy, 20, 8, ["umami"], fill="#7a5a3a", stroke="none")
    d.circle(x - 20, y - 36, 10, ["umami"], fill="#7fb05a", stroke="none")
    return d


def taste_bud():
    """Tongue surface with a papilla in section and a taste bud in its wall, taste hairs at the pore."""
    d = Doc()
    d.rect(0, 0, 720, 720, None, fill="#fff", stroke="none")
    d.path("M0,250 C100,250 140,150 220,150 C300,150 320,250 360,250 C400,250 420,150 500,150 C580,150 620,250 "
           "720,250 L720,720 L0,720 Z", None, fill="#ecaaa4", stroke=INK, stroke_width=3)
    d.path("M0,290 C100,290 140,190 220,190 C300,190 320,290 360,290 C400,290 420,190 500,190 C580,190 620,290 "
           "720,290", None, stroke="#e0928b", stroke_width=3)
    d.ellipse(330, 330, 48, 70, ["bud"], fill="#f6dcd0", stroke=INK, stroke_width=2.5, rot=-25)
    for k in range(-3, 4):
        d.ellipse(330 + k * 10, 330, 6, 54, ["bud"], fill="#ecc2b6", stroke=INK, stroke_width=1, rot=-25)
    d.path("M300,268 l-10,-16 M306,266 l-4,-18 M312,264 l2,-18", ["bud"], stroke=INK, stroke_width=2)
    d.path("M330,400 C340,480 360,560 380,720", None, stroke=P["nerve"], stroke_width=8)
    return d


def olfactory():
    """Nose and nasal cavity from the side: the olfactory epithelium is the patch in the roof of the cavity,
    under the cribriform plate, with the olfactory bulb above."""
    d = Doc()
    d.shape([(80, 120), (360, 110), (560, 180), (640, 330), (600, 520), (420, 600), (200, 620), (60, 560)], None,
            fill=P["skin"], stroke=INK, stroke_width=3)
    d.shape([(200, 520), (220, 330), (300, 250), (470, 250), (560, 330), (580, 500), (420, 560)], None,
            fill="#fff4ef", stroke=INK, stroke_width=2.5)
    for y in (330, 400, 470):
        d.path(f"M560,{y} C480,{y-30} 380,{y-10} 330,{y+15}", None, stroke="#e3b2a6", stroke_width=18)
    d.path("M300,240 L480,240", None, stroke=P["bone"], stroke_width=16)
    d.path("M300,252 C350,262 420,262 480,252", ["olf"], stroke="#f2cf6a", stroke_width=14)
    d.ellipse(390, 200, 90, 22, None, fill="#f3d27a", stroke=INK, stroke_width=2)
    for x in range(320, 470, 20):
        d.path(f"M{x},218 L{x},250", None, stroke=P["nerve"], stroke_width=3)
    d.path("M220,330 C160,330 110,420 120,500 L200,520", None, stroke=INK, stroke_width=3)
    return d


def cochlea_section():
    """One turn of the cochlea in cross section: three fluid-filled ducts; the organ of Corti sits on the
    basilar membrane in the middle duct, under the tectorial membrane."""
    d = Doc()
    d.circle(360, 360, 300, None, fill=P["bone"], stroke=INK, stroke_width=3)
    d.path("M120,360 C120,200 240,110 360,110 C480,110 600,200 600,360 Z", None, fill="#eef4f5", stroke=INK,
           stroke_width=2.5)
    d.path("M120,360 C120,520 240,610 360,610 C480,610 600,520 600,360 Z", None, fill="#eef4f5", stroke=INK,
           stroke_width=2.5)
    d.path("M200,360 L600,250 L600,360 Z", None, fill="#f5f0e2", stroke=INK, stroke_width=2.5)
    d.path("M200,360 L600,360", None, stroke=INK, stroke_width=4)
    d.path("M330,352 C360,320 420,318 470,330 L470,352 Z", ["corti"], fill="#f0b3c4", stroke=INK, stroke_width=2)
    for x in (360, 390, 415, 440):
        d.path(f"M{x},338 l0,-16", ["corti"], stroke=INK, stroke_width=2)
    d.path("M300,300 C360,296 440,300 500,318 L500,326 C440,310 360,308 300,310 Z", None, fill="#d8c9e8",
           stroke=INK, stroke_width=1.5)
    d.path("M200,360 C150,370 110,380 60,400", None, stroke=P["nerve"], stroke_width=14)
    return d


def retina():
    """Retina photoreceptors: rods (long, thin outer segments) and cones (short, tapered outer segments)."""
    d = Doc()
    d.rect(0, 0, 720, 120, None, fill="#5b4033", stroke="none")
    x = 40
    i = 0
    while x < 700:
        cone = i % 3 == 1
        if cone:
            d.path(f"M{x-16},440 L{x-16},330 L{x+16},330 L{x+16},440 Z", ["cones"], fill="#f1d3a8", stroke=INK,
                   stroke_width=2)
            d.path(f"M{x-14},330 L{x},210 L{x+14},330 Z", ["cones"], fill="#e8b36a", stroke=INK, stroke_width=2)
            d.ellipse(x, 470, 18, 22, ["cones"], fill=P["nuc"], stroke=INK, stroke_width=1.5)
            d.line([(x, 492), (x, 600)], ["cones"], stroke="#b49d86", stroke_width=6)
        else:
            d.rect(x - 9, 120, 18, 220, ["rods"], fill="#d9c0e6", stroke=INK, stroke_width=1.8, rx=6)
            d.rect(x - 9, 340, 18, 100, ["rods"], fill="#f1d3a8", stroke=INK, stroke_width=1.8)
            d.ellipse(x, 500 + (i % 2) * 30, 13, 16, ["rods"], fill=P["nuc"], stroke=INK, stroke_width=1.2)
            d.line([(x, 520 + (i % 2) * 30), (x, 600)], ["rods"], stroke="#b49d86", stroke_width=4)
        x += 46 if cone else 36
        i += 1
    d.rect(0, 600, 720, 120, None, fill="#f1dccf", stroke="none")
    return d


def brain_side():
    """Left side of the brain (front to the left): cerebrum with its gyri and sulci, the lateral sulcus,
    Broca's area in the frontal lobe, cerebellum and brainstem."""
    d = Doc()
    out = [(90, 330), (110, 220), (190, 130), (320, 85), (460, 95), (580, 160), (650, 270), (640, 380), (590, 440),
           (470, 470), (380, 455), (300, 470), (200, 450), (120, 410)]
    d.shape(out, ["cerebrum"], fill="#efcfcb", stroke=INK, stroke_width=3)
    # brainstem and cerebellum
    d.path("M400,440 C410,500 420,580 430,700 L480,700 C478,600 470,520 470,450 Z", ["brainstem"], fill="#e3b9b5",
           stroke=INK, stroke_width=2.5)
    d.shape([(470, 455), (590, 440), (650, 480), (640, 560), (560, 590), (480, 560)], ["cerebellum"],
            fill="#e8c4c4", stroke=INK, stroke_width=2.5)
    for k in range(5):
        d.curve([(490, 480 + k * 20), (570, 470 + k * 22), (640, 490 + k * 16)], ["cerebellum"], stroke="#c99a9a",
                stroke_width=2)
    # lateral sulcus, central sulcus, gyri
    d.curve([(190, 370), (290, 330), (400, 320), (470, 290)], None, stroke=INK, stroke_width=4)
    d.curve([(360, 92), (340, 180), (310, 260), (300, 330)], None, stroke=INK, stroke_width=4)
    d.path("M300,95 C285,180 255,260 245,345 L290,332 C300,260 325,180 345,92 Z", ["gyrus", "cerebrum"],
           fill="#e9c1bc", stroke=INK, stroke_width=2)
    for pts in ([(140, 200), (220, 200), (270, 170)], [(120, 270), (200, 260), (250, 240)],
                [(420, 120), (430, 200), (480, 250)], [(500, 140), (520, 230), (580, 280)],
                [(400, 360), (480, 350), (560, 360)], [(380, 410), (470, 410), (560, 420)],
                [(560, 200), (600, 250), (620, 330)]):
        d.curve(pts, None, stroke="#c98f8a", stroke_width=3)
    d.shape([(175, 305), (230, 280), (265, 300), (250, 345), (195, 355)], ["broca", "cerebrum"], fill="#e9c1bc",
            stroke=INK, stroke_width=2)
    return d


def brain_coronal():
    """The brain cut from ear to ear (coronal section): grey cortex, white matter, lateral ventricles, and deep in
    each hemisphere the basal nuclei (caudate nucleus beside the ventricle, putamen and globus pallidus further
    out), with the thalamus below."""
    d = Doc()
    d.shape([(360, 60), (520, 70), (640, 170), (660, 330), (610, 470), (500, 560), (360, 580), (220, 560),
             (110, 470), (60, 330), (80, 170), (200, 70)], None, fill="#c9a8a4", stroke=INK, stroke_width=3)
    d.shape([(360, 110), (500, 120), (600, 200), (615, 330), (570, 440), (480, 510), (360, 525), (240, 510),
             (150, 440), (105, 330), (120, 200), (220, 120)], None, fill="#f6efe8", stroke=INK, stroke_width=1.5)
    d.path("M360,62 L360,250", None, stroke=INK, stroke_width=3)
    d.path("M300,250 C330,240 390,240 420,250", None, stroke="#e6dccf", stroke_width=26)
    for s in (-1, 1):
        d.path(f"M{360+s*12},250 C{360+s*30},235 {360+s*70},240 {360+s*80},270 C{360+s*70},300 {360+s*30},300 "
               f"{360+s*12},290 Z", None, fill="#f4f8f8", stroke=INK, stroke_width=2)
        d.shape([(360 + s * 85, 250), (360 + s * 110, 265), (360 + s * 108, 300), (360 + s * 85, 310)],
                ["basal", "caudate"], fill="#b8968f", stroke=INK, stroke_width=2)
        d.shape([(360 + s * 175, 290), (360 + s * 200, 330), (360 + s * 195, 420), (360 + s * 160, 430),
                 (360 + s * 135, 380), (360 + s * 140, 320)], ["basal", "putamen"], fill="#b8968f", stroke=INK,
                stroke_width=2)
        d.shape([(360 + s * 135, 330), (360 + s * 130, 380), (360 + s * 110, 400), (360 + s * 105, 350)],
                ["basal", "pallidus"], fill="#cdb2ab", stroke=INK, stroke_width=2)
        d.shape([(360 + s * 20, 340), (360 + s * 85, 330), (360 + s * 95, 400), (360 + s * 40, 430),
                 (360 + s * 15, 400)], ["thalamus"], fill="#c4a29d", stroke=INK, stroke_width=2)
        for k in range(4):
            a = math.radians(200 + k * 25) if s < 0 else math.radians(-20 - k * 25)
            d.path(f"M{360 + 300*math.cos(a):.0f},{330 + 260*math.sin(a):.0f} L{360 + 250*math.cos(a):.0f},"
                   f"{330 + 215*math.sin(a):.0f}", None, stroke=INK, stroke_width=2.5)
    d.path("M330,440 C335,500 340,560 345,640 L375,640 C380,560 385,500 390,440 Z", None, fill="#e3b9b5",
           stroke=INK, stroke_width=2)
    return d
