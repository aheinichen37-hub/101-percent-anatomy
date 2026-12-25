"""A label-free copy of an OpenStax figure, the shared start of every pixel picture. v1.0.0.

What goes: the label text (found by OCR on the dark ink), the leader lines that start at a
label (grey strokes connected to a label box, plus long ruler-straight grey strokes), and any
hand-listed boxes or lines in tools/pixel/specs/figures.json. What stays: everything drawn,
including the thin brown or dark lines that divide body regions and draw faces (style 1.2.0).

Results are cached in tools/pixel/cache/ (not committed); delete a file there to rebuild it.

    from clean import clean_figure; rgb = clean_figure("1.12")
"""
import json
import os
import re

import cv2
import numpy as np
import pytesseract
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
CACHE = os.path.join(HERE, "cache")
FIGSPEC = os.path.join(HERE, "specs", "figures.json")


def fig_opts(fig):
    from pixel_cards import load_specs
    return load_specs("figures").get(fig, {})


def ocr_boxes(img):
    """Label text boxes: OCR on the dark ink only, at 3x."""
    g = img.convert("L")
    big = g.resize((g.width * 3, g.height * 3), Image.LANCZOS)
    big = Image.fromarray(((np.asarray(big) > 110) * 255).astype(np.uint8))
    d = pytesseract.image_to_data(big, config="--psm 11", output_type=pytesseract.Output.DICT)
    out = []
    for i, t in enumerate(d["text"]):
        if t.strip() and float(d["conf"][i]) > 35 and re.search(r"[A-Za-z]{2}|\([A-Z]+\)", t):
            x, y, w, h = (d[k][i] // 3 for k in ("left", "top", "width", "height"))
            out.append((x, y, x + w, y + h))
    return out


def chroma(im):
    lab = cv2.cvtColor(im, cv2.COLOR_RGB2LAB).astype(np.float32)
    return np.hypot(lab[..., 1] - 128, lab[..., 2] - 128)


def follow(out, thin, xs, ys, boxm, gap=7, reach=320):
    """A leader crossing the drawing changes colour and drops out of the grey test; carry it on
    straight from its far end while there is still a thin stroke under it."""
    pts = np.stack([xs, ys], 1).astype(np.float32)
    vx, vy, x0, y0 = cv2.fitLine(pts, cv2.DIST_L2, 0, 0.01, 0.01).ravel()
    t = (pts[:, 0] - x0) * vx + (pts[:, 1] - y0) * vy
    H, W = thin.shape
    for end, sgn in ((t.max(), 1), (t.min(), -1)):
        ex, ey = x0 + vx * end, y0 + vy * end
        if 0 <= int(ey) < H and 0 <= int(ex) < W and boxm[int(ey), int(ex)]:
            continue                                  # this end is at the label
        miss, last = 0, (int(ex), int(ey))
        for step in range(1, reach):
            px_, py_ = ex + sgn * vx * step, ey + sgn * vy * step
            ix, iy = int(round(px_)), int(round(py_))
            if not (1 <= ix < W - 1 and 1 <= iy < H - 1):
                break
            if thin[iy - 1:iy + 2, ix - 1:ix + 2].any():
                miss, last = 0, (ix, iy)
            else:
                miss += 1
                if miss > gap:
                    break
        cv2.line(out, (int(ex), int(ey)), last, 255, 3)


def leader_mask(rgb, boxes, keep_lines=False):
    """Grey strokes that run into a label box, and long straight grey strokes anywhere."""
    gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    k5 = np.ones((5, 5), np.uint8)
    thin = (cv2.morphologyEx(gray, cv2.MORPH_BLACKHAT, k5) > 18) | (cv2.morphologyEx(gray, cv2.MORPH_TOPHAT, k5) > 26)
    ch, cch = chroma(rgb), chroma(cv2.medianBlur(rgb, 7))
    grey = (ch < 16) | (ch < 0.6 * cch)
    cand = (thin & grey).astype(np.uint8)
    cand = cv2.morphologyEx(cand, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    boxm = np.zeros(gray.shape, np.uint8)
    for x0, y0, x1, y1 in boxes:
        cv2.rectangle(boxm, (x0 - 8, y0 - 6), (x1 + 8, y1 + 6), 1, -1)
    n, cc, st, _ = cv2.connectedComponentsWithStats(cand, connectivity=8)
    out = np.zeros(gray.shape, np.uint8)
    touch = set(np.unique(cc[boxm > 0])) - {0}
    for c in range(1, n):
        x, y, w, h, area = st[c]
        if area < 10:
            continue
        sub = cc[y:y + h, x:x + w] == c
        ys, xs = np.nonzero(sub)
        pts = np.stack([xs, ys], 1).astype(np.float32)
        pts -= pts.mean(0)
        ev = np.linalg.eigvalsh(np.cov(pts.T)) if len(pts) > 2 else np.array([0, 0])
        long_straight = 4 * np.sqrt(max(ev[-1], 0)) > 40 and ev[-1] > 60 * max(ev[0], 0.05)
        if (c in touch and not keep_lines) or (long_straight and not keep_lines) or (c in touch and long_straight):
            out[y:y + h, x:x + w][sub] = 255
            if c in touch and len(xs) > 12:
                follow(out, thin, xs + x, ys + y, boxm)
    if not keep_lines:                                # long straight grey runs, even when they merge
        lines = cv2.HoughLinesP(cand * 255, 1, np.pi / 360, 20, minLineLength=35, maxLineGap=3)
        if lines is not None:
            for x1, y1, x2, y2 in np.asarray(lines).reshape(-1, 4).tolist():
                cv2.line(out, (x1, y1), (x2, y2), 255, 3)
        out &= cv2.dilate(cand * 255, np.ones((3, 3), np.uint8))
    return out


def clean_figure(fig, crop=None, use_cache=True):
    """RGB array of the figure (or a crop of it in figure pixels) with labels and leaders gone."""
    opts = fig_opts(fig)
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, f"clean-{fig}.png")
    if use_cache and os.path.exists(path) and os.path.getmtime(path) > os.path.getmtime(__file__) \
            and all(os.path.getmtime(path) > os.path.getmtime(f)
                    for f in __import__("glob").glob(os.path.join(HERE, "specs", "figures*.json"))):
        rgb = np.asarray(Image.open(path).convert("RGB"))
    else:
        img = Image.open(os.path.join(REPO, "figs", fig + ".jpg")).convert("RGB")
        rgb = np.ascontiguousarray(np.asarray(img))
        boxes = ocr_boxes(img)
        for kx0, ky0, kx1, ky1 in opts.get("keep_boxes", []):   # OCR misreads of drawing (hand list)
            boxes = [b for b in boxes if b[2] < kx0 or b[0] > kx1 or b[3] < ky0 or b[1] > ky1]
        # "protect": drawn parts that OCR mistakes for text (hairs, fibres); OCR boxes centred
        # in one are dropped (hand "wipe" boxes still apply)
        prot = opts.get("protect", [])
        boxes = [b for b in boxes if not any(p[0] <= (b[0] + b[2]) / 2 <= p[2] and p[1] <= (b[1] + b[3]) / 2 <= p[3]
                                             for p in prot)]
        boxes += [tuple(b) for b in opts.get("wipe", [])]
        gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
        leaders = leader_mask(rgb, boxes, opts.get("keep_lines", False))
        for x0, y0, x1, y1 in opts.get("hold", []):   # drawn outlines the auto leader test takes: keep
            leaders[y0:y1, x0:x1] = 0                    # (hand erase_lines below still apply)
        thin_m = np.zeros(gray.shape, np.uint8)
        for x1, y1, x2, y2 in opts.get("erase_lines", []):
            # thin_erase: only the leader's own ink under the hand line is redrawn, so drawn
            # outlines beside it stay sharp (dense figures where leaders run along the drawing)
            cv2.line(thin_m if opts.get("thin_erase") or opts.get("narrow_erase") else leaders, (x1, y1), (x2, y2), 255, 5 if opts.get("thin_erase") else 3)
        if opts.get("thin_erase"):
            bg = cv2.morphologyEx(gray, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)).astype(np.int16)
            ink = (bg - gray.astype(np.int16) > 25) & (thin_m > 0)
            thin_m = cv2.dilate(ink.astype(np.uint8), np.ones((5, 5), np.uint8)) * 255
        narrow = None
        if opts.get("narrow_erase"):   # line art: take out only the leader's own ink, repaired crisply
            narrow = np.zeros(gray.shape, np.uint8)
            for x1, y1, x2, y2 in opts.get("erase_lines", []):
                cv2.line(narrow, (x1, y1), (x2, y2), 255, int(opts["narrow_erase"]))
            narrow[gray > 215] = 0
            thin_m[:] = 0
        boxm = np.zeros(gray.shape, np.uint8)
        for x0, y0, x1, y1 in boxes:
            cv2.rectangle(boxm, (x0 - 2, y0 - 2), (x1 + 2, y1 + 2), 255, -1)
        box = cv2.dilate(boxm, np.ones((5, 5), np.uint8)) > 0
        paper = box & (cv2.medianBlur(rgb, 21).min(-1) > 225)
        glyph = box & (gray < 165) & ~paper
        out = rgb.copy()
        out[paper] = 255
        inp = glyph | (cv2.dilate(leaders, np.ones((3, 3), np.uint8)) > 0)
        inp = cv2.dilate(inp.astype(np.uint8), np.ones((3, 3), np.uint8)) * 255
        inp |= thin_m
        rgb = cv2.inpaint(out, inp, 3, cv2.INPAINT_TELEA)
        if narrow is not None:
            rgb = cv2.inpaint(rgb, narrow, 2, cv2.INPAINT_NS)
            v = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
            rgb[narrow > 0] = 255
            # redraw outline strokes that crossed a leader: dark on both sides, off the leader's line
            src = gray.copy()
            H, W = gray.shape
            half = int(opts["narrow_erase"]) // 2 + 2
            for x1, y1, x2, y2 in opts.get("erase_lines", []):
                base = np.arctan2(y2 - y1, x2 - x1)
                on = np.zeros(gray.shape, np.uint8)
                cv2.line(on, (x1, y1), (x2, y2), 255, int(opts["narrow_erase"]))
                on[narrow == 0] = 0
                for y, x in zip(*np.nonzero(on)):
                    for turn in range(30, 151, 10):
                        a = base + np.radians(turn)
                        ux, uy = np.cos(a), np.sin(a)
                        ok = all(any(0 <= int(round(y + s * uy * r)) < H and 0 <= int(round(x + s * ux * r)) < W
                                     and src[int(round(y + s * uy * r)), int(round(x + s * ux * r))] < 120
                                     and narrow[int(round(y + s * uy * r)), int(round(x + s * ux * r))] == 0
                                     for r in range(2, half + 3)) for s in (1, -1))
                        if ok:
                            rgb[y, x] = (40, 36, 40)
                            break
        if opts.get("fill"):               # line art: paper enclosed by the drawing is the bone itself
            fo = opts["fill"]
            paper_m = (rgb.min(-1) > fo.get("paper", 200)).astype(np.uint8)
            if fo.get("close"):            # bridge pinholes in the outline before finding the inside
                lines_m = cv2.dilate(1 - paper_m, np.ones((fo["close"], fo["close"]), np.uint8))
                paper_m = paper_m & (1 - lines_m) | (paper_m & 0)
            n, cc = cv2.connectedComponents(paper_m, connectivity=4)
            H, W = paper_m.shape
            edge = set(np.unique(np.concatenate([cc[0], cc[-1], cc[:, 0], cc[:, -1]])))
            keep = {int(cc[y, x]) for x, y in fo.get("keep", [])}
            inside = np.isin(cc, [c for c in range(1, n) if c not in edge and c not in keep])
            if fo.get("close"):            # grow back over the bridged band
                inside = cv2.dilate(inside.astype(np.uint8), np.ones((fo["close"], fo["close"]), np.uint8)).astype(bool) \
                    & (rgb.min(-1) > fo.get("paper", 200))
            if fo.get("close"):            # second pass: small paper slivers walled in by strokes
                pm2 = (rgb.min(-1) > fo.get("paper", 200)).astype(np.uint8)
                pm2[inside] = 0
                n2, cc2, st2, _ = cv2.connectedComponentsWithStats(pm2, connectivity=4)
                edge2 = set(np.unique(np.concatenate([cc2[0], cc2[-1], cc2[:, 0], cc2[:, -1]])))
                small = [c for c in range(1, n2) if c not in edge2 and st2[c, cv2.CC_STAT_AREA] < fo.get("sliver", 400)]
                inside = inside | np.isin(cc2, small)
            for x0, y0, x1, y1 in fo.get("only", []) or [(0, 0, W, H)]:
                sub = np.zeros_like(inside)
                sub[y0:y1, x0:x1] = True
                rgb[inside & sub] = fo["rgb"]
        for ln in opts.get("draw", []):    # a drawn line of the figure itself too pale to survive, traced
            pts = np.int32(ln["pts"]).reshape(-1, 1, 2)
            cv2.polylines(rgb, [pts], False, tuple(int(c) for c in ln["rgb"]), int(ln.get("w", 3)))
        Image.fromarray(rgb).save(path)
    if crop:
        x0, y0, x1, y1 = crop
        rgb = rgb[y0:y1, x0:x1]
    return np.ascontiguousarray(rgb)
