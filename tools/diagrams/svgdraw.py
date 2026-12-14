"""Drawn diagrams for idea and process cards, v1.0.0.

Andrew chose option B (2026-12-13): pictures for structures plus simple diagrams for the idea and process cards.
A scene is a function that adds shapes to a Doc. Every shape can carry region names; a card highlights some
regions. The doc renders twice through rsvg-convert:
    picture  - the drawing, with the highlighted regions filled (or stroked) in the highlight blue
    mask     - the same drawing in black with only the highlighted regions in white, so anything drawn on top
               of a highlighted region still hides it
No text is drawn in a scene: the picture must not give the answer away.
"""
import os, subprocess, tempfile

HL = "#00c3ff"                       # same blue as the 3D renders (anat3d.render.HIGHLIGHT)
INK = "#4a4038"
SIZE = 720

# palette (no blues: blue means "this one")
P = dict(
    skin="#f1d3bf", flesh="#eab9a6", tissue="#f6d9d3", muscle="#d78b7e", muscle2="#c97466",
    bone="#ebe4cf", bone2="#d9cfb2", spongy="#e6dcc0", cart="#e3ecec", fat="#f6e7a8", nerve="#f0cf5c",
    artery="#d65a4e", vein="#8a6fae", lymph="#8fc98a", fluid="#fbf3d4", gland="#e6a9c4", organ="#d9a08a",
    liver="#a9604e", bile="#9fbd52", lung="#efb7b4", wall="#e8c0b8", plasma="#f7e3a0", rbc="#d9463e",
    cyto="#f4d6e0", nuc="#8e5fa3", grey="#bdb6ad", gray2="#d8d2ca", white="#ffffff", ecg="#2f2a26",
    paper="#fbf4ee", grid="#f0d5cf", food="#c98d4a", green="#9cc56f", yellow="#f2d65c")


def _attrs(d):
    return " ".join(f'{k.replace("_", "-")}="{v}"' for k, v in d.items() if v is not None)


class Doc:
    def __init__(self, w=SIZE, h=SIZE, bg="#ffffff"):
        self.w, self.h, self.bg = w, h, bg
        self.els = []          # (tag, attrs, regions, inner)
        self.defs = []

    def add(self, tag, regions=None, inner="", **a):
        if isinstance(regions, str):
            regions = [regions]
        a.setdefault("stroke", INK)
        a.setdefault("stroke_width", 2.5)
        a.setdefault("stroke_linejoin", "round")
        a.setdefault("stroke_linecap", "round")
        self.els.append((tag, a, set(regions or []), inner))
        return self

    # shorthands -----------------------------------------------------------------------------------------
    def path(self, d, r=None, fill="none", **a):
        return self.add("path", r, d=d, fill=fill, **a)

    def circle(self, cx, cy, rad, r=None, fill="none", **a):
        return self.add("circle", r, cx=f"{cx:.1f}", cy=f"{cy:.1f}", r=f"{rad:.1f}", fill=fill, **a)

    def ellipse(self, cx, cy, rx, ry, r=None, fill="none", rot=0, **a):
        if rot:
            a["transform"] = f"rotate({rot} {cx} {cy})"
        return self.add("ellipse", r, cx=f"{cx:.1f}", cy=f"{cy:.1f}", rx=f"{rx:.1f}", ry=f"{ry:.1f}", fill=fill, **a)

    def rect(self, x, y, w, h, r=None, fill="none", rx=0, **a):
        return self.add("rect", r, x=x, y=y, width=w, height=h, rx=rx, fill=fill, **a)

    def line(self, pts, r=None, **a):
        a.setdefault("fill", "none")
        return self.add("path", r, d=poly(pts, closed=False), **a)

    def shape(self, pts, r=None, fill="none", smooth=True, **a):
        return self.add("path", r, d=(spline(pts, True) if smooth else poly(pts)), fill=fill, **a)

    def curve(self, pts, r=None, **a):
        a.setdefault("fill", "none")
        return self.add("path", r, d=spline(pts, False), **a)

    # render ---------------------------------------------------------------------------------------------
    def svg(self, hl=(), mask=False):
        hl = set(hl)
        out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
               f'viewBox="0 0 {self.w} {self.h}">']
        if self.defs:
            out.append("<defs>" + "".join(self.defs) + "</defs>")
        out.append(f'<rect width="{self.w}" height="{self.h}" fill="{"#000" if mask else self.bg}"/>')
        for tag, a, regs, inner in self.els:
            a = dict(a)
            on = bool(regs & hl)
            tint = a.pop("tint", None)
            if tint:                       # a see-through highlight laid over a panel, only when chosen
                if not on:
                    continue
                if mask:
                    a.update(fill="#fff", stroke="#fff")
                else:
                    a.update(fill=HL, fill_opacity=0.38, stroke=HL, stroke_width=9)
                out.append(f"<{tag} {_attrs(a)}/>")
                continue
            filled = a.get("fill") not in (None, "none")
            if mask:
                col = "#fff" if on else "#000"
                if filled:
                    a["fill"] = col
                if a.get("stroke") not in (None, "none"):
                    a["stroke"] = col
                    if on and not filled:
                        a["stroke_width"] = float(a.get("stroke_width", 2.5)) + 6
                a.pop("opacity", None)
                a.pop("fill_opacity", None)
                if not on and not filled and a.get("stroke") in (None, "none"):
                    continue
            elif on:
                if filled:
                    a["fill"] = HL
                    a.pop("fill_opacity", None)
                else:
                    a["stroke"] = HL
                    a["stroke_width"] = max(float(a.get("stroke_width", 2.5)), 5)
            out.append(f"<{tag} {_attrs(a)}>{inner}</{tag}>" if inner else f"<{tag} {_attrs(a)}/>")
        out.append("</svg>")
        return "\n".join(out)

    def regions(self):
        r = set()
        for _, _, regs, _ in self.els:
            r |= regs
        return r


def rasterize(svg_text, out_png):
    with tempfile.NamedTemporaryFile("w", suffix=".svg", delete=False) as f:
        f.write(svg_text)
        name = f.name
    try:
        subprocess.run(["rsvg-convert", "-w", str(SIZE), "-h", str(SIZE), "-o", out_png, name], check=True)
    finally:
        os.unlink(name)


# geometry helpers -------------------------------------------------------------------------------------------
def poly(pts, closed=True):
    s = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return s + (" Z" if closed else "")


def spline(pts, closed=True, t=0.5):
    """Smooth Catmull-Rom curve through the points, as cubic Beziers."""
    n = len(pts)
    if n < 3:
        return poly(pts, closed)
    P = list(pts)
    segs = []
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        p0 = P[(i - 1) % n] if closed or i > 0 else P[0]
        p1, p2 = P[i], P[(i + 1) % n]
        p3 = P[(i + 2) % n] if closed or i + 2 < n else P[-1]
        c1 = (p1[0] + (p2[0] - p0[0]) * t / 3, p1[1] + (p2[1] - p0[1]) * t / 3)
        c2 = (p2[0] - (p3[0] - p1[0]) * t / 3, p2[1] - (p3[1] - p1[1]) * t / 3)
        segs.append(f"C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}")
    return f"M{P[0][0]:.1f},{P[0][1]:.1f} " + " ".join(segs) + (" Z" if closed else "")


def blob(cx, cy, rx, ry, n=10, wob=0.08, seed=0, rot=0):
    """A soft irregular closed outline (a cell, a lobule)."""
    import math, random
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n
        k = 1 + rnd.uniform(-wob, wob)
        x, y = rx * k * math.cos(a), ry * k * math.sin(a)
        c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        out.append((cx + x * c - y * s, cy + x * s + y * c))
    return out


def offset_ring(pts_outer, pts_inner):
    """Path for the band between two closed outlines (evenodd)."""
    return spline(pts_outer, True) + " " + spline(list(reversed(pts_inner)), True)
