"""Rebuild card pictures as pixel art (pixel style v1.1.0). Version 1.0.0.

For each card id:
  figs/id/<id>-q.jpg  pixel art of the shipped picture (same crop, so the marker spot stays)
  figs/id/<id>-m.png  the shipped marker, snapped to the same pixel grid
  figs/id/<id>-a.jpg  pixel q + marker + the answer on a pixel-font plate with a leader line

Sources are read from git at BASE_REV (b534dd0, app 4.7.1: the last commit before any pixel
art), never from figs/id, so a rerun never pixelates pixel art twice. A shallow clone fetches
that commit on first use. Every card built is listed in tools/pixel/reports/cards-<batch>.json; the
older picture builds (idimg, patch_pics, diagrams) skip the cards listed there. Art is drawn at 1/3 size and scaled up 3x with nearest neighbour; JPEGs are
saved at quality 95 without chroma subsampling so flat colours stay flat.

  python3 tools/pixel/build_cards.py --cards ch1-reg-10,ch1-cav-1 [--rev b534dd0] [--out figs/id]
  python3 tools/pixel/build_cards.py --batch 1     # ids from tools/pixel/batches.json
"""
import argparse
import io
import json
import os
import subprocess
import sys

import cv2
import numpy as np
import keep_art
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import pixelize as px  # noqa: E402
import restore as rs  # noqa: E402
from clean import clean_figure  # noqa: E402
from pixel_cards import load_specs  # noqa: E402

F = 3
# Silkscreen at 2x its 8-px grid: the card art is only 240 px wide, so 8 px text would show
# about 7 px tall on a phone. 16 px keeps every stroke on whole pixels.
FONT = ImageFont.truetype(os.path.join(HERE, "Silkscreen-Regular.ttf"), 16)
LINE = 12        # cap height 10 + 2 px gap
TOP = 7          # Silkscreen's ascent above the caps at this size
HILITE = (0x4f, 0xd4, 0xff)
HILITE_DARK = (0x1f, 0x9f, 0xd0)
PLATE = (0xfb, 0xf7, 0xef)
INK = px.OUTLINE


RESTORED = {}
# figures of whole people (faces, bodies): flat skin, the drawing's lines carry the form (style 1.2.0)
PEOPLE = {"1.12", "1.13", "1.14", "1.16", "11.11", "11.14", "11.15", "11.16", "11.29", "11.32"}
PEOPLE_DECKS = {"ch1-reg", "ch1-pl", "ch1-cav", "ch1-abd", "ch1-dir"}
_R = json.load(open(os.path.join(REPO, "tools/idimg/report.json")))
FIGS = {k: v["fig"] for k, v in _R.items() if v.get("status") == "ok" and v.get("fig")}


BASE_REV = "b534dd0"


def ensure_rev(rev):
    ok = subprocess.run(["git", "-C", REPO, "cat-file", "-e", rev + "^{commit}"], capture_output=True).returncode == 0
    if not ok:
        subprocess.run(["git", "-C", REPO, "fetch", "--depth", "1", "origin", rev], check=True, capture_output=True)


def git_bytes(rev, path):
    return subprocess.run(["git", "-C", REPO, "show", f"{rev}:{path}"], check=True,
                          capture_output=True).stdout


def card_names():
    sys.path.insert(0, os.path.join(REPO, "tools", "readings"))
    out = subprocess.run([sys.executable, os.path.join(REPO, "tools/readings/dump_cards.py"),
                          os.path.join(REPO, "index.html"), "/tmp/_cards.json"], capture_output=True)
    names = {}
    for u in json.load(open("/tmp/_cards.json")):
        for d in u["decks"]:
            for it in d["items"]:
                names[it["id"]] = it["name"]
    return names


# decks whose answer is an area of the body: the whole area is filled, bounded by the drawing's
# own region lines (style 1.2.0), like the painted 3D bones; hand cuts in specs/regions.json
REGION_DECKS = {"ch1-reg"}
REGIONS = os.path.join(HERE, "specs", "regions.json")
REGION_LOG = {}
CONTEXT_LOG = {}


def region_mask(small, marker, cid, M=None, k=1.0):
    """Flood the body area under the marker, stopped by outline pixels. None if it leaks."""
    spec = load_specs("regions").get(cid, {})
    if spec.get("poly") and M is not None:                # hand outline in figure pixels
        pts = np.float32(spec["poly"])
        q = (pts @ M[:, :2].T + M[:, 2]) / F
        poly = np.zeros(small.shape, np.uint8)
        if spec.get("ellipse"):                          # soft parts of the face read better round
            (x0, y0), (x1, y1) = q.min(0), q.max(0)
            cv2.ellipse(poly, (int((x0 + x1) / 2), int((y0 + y1) / 2)),
                        (max(1, int((x1 - x0) / 2)), max(1, int((y1 - y0) / 2))), 0, 0, 360, 1, -1)
        else:
            cv2.fillPoly(poly, [np.round(q).astype(np.int32)], 1)
        poly = poly.astype(bool)
        body = small != px.LBG
        # snap to the drawing: areas the figure's own lines close off are taken whole when the
        # outline covers most of them, and dropped when it barely touches them
        walls = (small == px.LOUT) | ~body
        n, cc = cv2.connectedComponents((~walls).astype(np.uint8), connectivity=4)
        reg = np.zeros(small.shape, bool)
        for c in np.unique(cc[poly & ~walls]):
            if c == 0:
                continue
            cell = cc == c
            ov = (cell & poly).sum() / cell.sum()
            if ov > 0.55 and cell.sum() < 4 * poly.sum():
                reg |= cell
            elif ov > 0.08 or cell.sum() >= 4 * poly.sum():
                reg |= cell & poly
        reg |= cv2.dilate(reg.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & (small == px.LOUT) & poly
        if spec.get("whole"):                            # hair and all: the whole outlined area
            reg = poly & body
        while 0 < reg.sum() < 0.0015 * reg.size:      # too small to see (or to pass correctness)
            reg = cv2.dilate(reg.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & body
        REGION_LOG[cid] = {"status": "poly", "px": int(reg.sum())}
        return reg if reg.sum() >= 6 else None
    ys, xs = np.nonzero(marker)
    if not len(xs):
        return None
    if spec.get("seed"):
        sx, sy = spec["seed"]
    else:
        sx, sy = int(np.median(xs)), int(np.median(ys))
    walls = (small == px.LOUT) | (small == px.LBG)
    for x0, y0, x1, y1 in spec.get("cuts", []):             # close a region the drawing leaves open
        cut = np.zeros(small.shape, np.uint8)
        cv2.line(cut, (x0, y0), (x1, y1), 1, 1)
        walls |= cut.astype(bool)
    if walls[sy, sx]:                                       # seed on a line: nearest open pixel
        free = np.argwhere(~walls)
        d = ((free - [sy, sx]) ** 2).sum(1)
        sy, sx = free[d.argmin()]
    m = (~walls).astype(np.uint8)
    n, cc = cv2.connectedComponents(m, connectivity=4)
    reg = cc == cc[sy, sx]
    body = (small != px.LBG).sum()
    frac = reg.sum() / max(1, body)
    REGION_LOG[cid] = {"frac": round(float(frac), 3), "seed": [int(sx), int(sy)]}
    if frac > spec.get("max_frac", 0.3) or reg.sum() < 12:
        REGION_LOG[cid]["status"] = "leak" if frac > 0.3 else "tiny"
        return None
    REGION_LOG[cid]["status"] = "ok"
    # include the region's own outline pixels so the fill reaches its edges
    edge = cv2.dilate(reg.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & (small == px.LOUT)
    return reg | edge


CONTEXT = os.path.join(HERE, "specs", "context.json")
CUE_INK = (0x6d, 0x66, 0x70)


def deck_answers(cid):
    import re as _re
    deck = cid.rsplit("-", 1)[0]
    out = set()
    for u in json.load(open("/tmp/_cards.json")):
        for d in u["decks"]:
            if d["id"] == deck:
                for it in d["items"]:
                    out.add(it["name"].lower())
                    out |= {a.lower() for a in it.get("accept", [])}
    return out


def add_context(art, fig, M, cid):
    """Grey context labels and direction cues, drawn on the pixel grid. A label is skipped if it
    names any answer in the card's deck, so context never gives a question away."""
    spec = load_specs("context").get(fig)
    if not spec or M is None:
        return art, []
    img = Image.fromarray(art)
    d = ImageDraw.Draw(img)
    d.fontmode = "1"
    H, W = art.shape[:2]
    answers = deck_answers(cid)
    used = []
    for lb in spec.get("labels", []):
        t = lb["text"].lower()
        if any(t in a or a in t for a in answers):
            continue
        x, y = (np.float32(lb["pt"]) @ M[:, :2].T + M[:, 2]) / F
        if not (6 <= x < W - 6 and 6 <= y < H - 6):
            continue
        text = lb["text"].upper()
        tw = int(FONT.getlength(text))
        bx = int(min(max(2, x - tw / 2 - 3), W - tw - 8))
        by = int(min(max(2, y - 7), H - 16))
        d.rectangle((bx, by, bx + tw + 5, by + 13), fill=PLATE, outline=CUE_INK)
        d.text((bx + 3, by + 2 - TOP), text, font=FONT, fill=CUE_INK)
        used.append(text)
    # direction cues for the panel this crop sits in
    inv = cv2.invertAffineTransform(M)
    cx = (inv @ np.float32([W * F / 2, H * F / 2, 1]))[0]
    for pn in spec.get("panels", []):
        if pn["x"][0] <= cx < pn["x"][1]:
            for corner, text in pn["cues"].items():
                tw = int(FONT.getlength(text))
                x = 3 if corner[1] == "l" else W - tw - 3
                y = 3 if corner[0] == "t" else H - 14
                d.rectangle((x - 2, y - 2, x + tw + 1, y + 11), fill=PLATE)
                d.text((x, y - TOP), text, font=FONT, fill=CUE_INK)
                used.append(text)
            break
    return np.asarray(img), used


def draw_cue(art, corner, text):
    img = Image.fromarray(np.ascontiguousarray(art))
    d = ImageDraw.Draw(img)
    d.fontmode = "1"
    W, H = img.size
    tw = int(FONT.getlength(text))
    x = 3 if corner[1] == "l" else W - tw - 3
    y = 3 if corner[0] == "t" else H - 14
    d.rectangle((x - 2, y - 2, x + tw + 1, y + 11), fill=PLATE)
    d.text((x, y - TOP), text, font=FONT, fill=CUE_INK)
    return np.asarray(img)


def snap_mask(m_rgba):
    """Marker alpha -> art-grid boolean mask, plus the alpha level it was drawn at."""
    a = np.asarray(m_rgba)[..., 3].astype(np.float32)
    H, W = a.shape
    blk = a[:H // F * F, :W // F * F].reshape(H // F, F, W // F, F).mean((1, 3))
    top = a.max() if a.max() > 0 else 255
    return blk > 0.40 * top, int(top)


SMALL = ImageFont.truetype(os.path.join(HERE, "Silkscreen-Regular.ttf"), 8)


def wrap(name, font, width):
    words = name.upper().split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if cur and font.getlength(t) > width:
            lines.append(cur)
            cur = w
        else:
            cur = t
    lines.append(cur)
    return lines if len(lines) <= 2 else [lines[0], " ".join(lines[1:])]


def place_plate(W, H, box, pw, ph, gap=6):
    """Right, left, below or above the marker, fully inside the picture and clear of it."""
    x0, y0, x1, y1 = box
    cy, cx = (y0 + y1) // 2, (x0 + x1) // 2
    clampy = lambda y: max(0, min(H - ph, y))
    clampx = lambda x: max(0, min(W - pw, x))
    cands = [(x1 + gap, clampy(cy - ph // 2)), (x0 - gap - pw, clampy(cy - ph // 2)),
             (clampx(cx - pw // 2), y1 + gap), (clampx(cx - pw // 2), y0 - gap - ph)]
    for bx, by in cands:
        if 0 <= bx and bx + pw <= W and 0 <= by and by + ph <= H:
            return bx, by
    return None


def answer_art(q_art, mask, name, dot=None, plate=None, free=False, snap=False):
    """dot / plate: optional hand spots in art px (specs/cards-batch-N.json) for markers whose
    centre is not on the structure (rings) or whose plate would cover the drawing.
    snap (specs/answer*.json): a marker in several pieces gets the dot on the nearest piece."""
    arr = q_art.copy()
    inner = cv2.erode(mask.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
    rim = mask & ~inner
    yy, xx = np.mgrid[0:mask.shape[0], 0:mask.shape[1]]
    arr[inner & ((xx + yy) % 2 == 0)] = HILITE        # 50% dither keeps the structure visible
    arr[rim] = HILITE_DARK
    img = Image.fromarray(arr)
    d = ImageDraw.Draw(img)
    d.fontmode = "1"
    W, H = img.size
    ys, xs = np.nonzero(mask)
    if len(xs):
        box = (int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max()))
        x, y = int(xs.mean()), int(ys.mean())
        if snap and not mask[y, x]:      # a marker in several pieces: the dot goes on the nearest piece
            k = int(((xs - x) ** 2 + (ys - y) ** 2).argmin())
            x, y = int(xs[k]), int(ys[k])
    else:
        x, y = W // 2, H // 2
        box = (x, y, x, y)
    if dot:                                            # hand spot, snapped onto the marker
        x, y = dot
        if len(xs) and not free and not mask[min(y, H - 1), min(x, W - 1)]:
            k = int(((xs - x) ** 2 + (ys - y) ** 2).argmin())
            x, y = int(xs[k]), int(ys[k])
    spot = None
    tries = [(FONT, LINE, TOP, 150), (SMALL, 7, 4, 100)]
    if W < 160:                         # a narrow picture: wrap the small font to its width too
        tries.append((SMALL, 7, 4, W - 10))
    for font, line, top, width in tries:
        lines = wrap(name, font, width)
        tw = int(max(font.getlength(l) for l in lines))
        th = line * len(lines) - 2
        pw, ph = tw + 8, th + 8
        spot = tuple(plate) if plate else place_plate(W, H, box, pw, ph)
        if spot:
            break
    if spot is None:                                   # last resort: top-left corner
        spot = (0, 0)
    bx, by = spot
    # leader from the plate's nearest edge to the marker's edge, then a 2x2 dot on the spot
    ex = min(max(x, bx), bx + pw - 1)
    ey = min(max(y, by), by + ph - 1)
    d.line((ex, ey, x, y), fill=INK, width=1)
    d.rectangle((x - 1, y - 1, x, y), fill=INK)
    d.rectangle((bx, by, bx + pw - 1, by + ph - 1), fill=PLATE, outline=INK)
    for i, l in enumerate(lines):
        d.text((bx + 4, by + 4 + line * i - top), l, font=font, fill=INK)
    return img


def hand_colours(q, cspec, M):
    """Hand colour fixes from specs/cards-batch-N.json (opt-in per card):
    recolor: [[src, dst, tol]] flat scene colours the palette would lose;
    paint (applied first): [{"poly": figure px or "box": picture px (optional), "median": k, "min": channel floor, "hue"/"sat"/"val":
    [lo, hi] colour window, "to": hex}] pale parts of a figure (white
    tendons, floor shadows) that would otherwise read as background."""
    if not (cspec.get("recolor") or cspec.get("paint")):
        return q
    qa = np.asarray(q).astype(np.int16).copy()
    for pt in cspec.get("paint", []):
        if "box" in pt:                              # picture px (drawn scenes have no figure)
            inside = np.zeros(qa.shape[:2], bool)
            x0, y0, x1, y1 = pt["box"]
            inside[y0:y1, x0:x1] = True
        elif "poly" in pt:
            if M is None:
                continue
            poly = np.float32(pt["poly"]) @ M[:, :2].T + M[:, 2]
            inside = np.zeros(qa.shape[:2], np.uint8)
            cv2.fillPoly(inside, [np.round(poly).astype(np.int32)], 1)
            inside = inside > 0
        else:                                        # no outline: the whole picture
            inside = np.ones(qa.shape[:2], bool)
        if pt.get("median"):                         # fine hatching that pixelates to smudges
            sm = cv2.medianBlur(np.clip(qa, 0, 255).astype(np.uint8), pt["median"]).astype(np.int16)
            qa[inside] = sm[inside]
        if pt.get("to"):
            sel = inside & (qa.min(-1) >= pt.get("min", 0))
            if "hue" in pt or "sat" in pt or "val" in pt:   # colour window, HSV in 0-360 / 0-1
                hsv = cv2.cvtColor(np.clip(qa, 0, 255).astype(np.uint8), cv2.COLOR_RGB2HSV_FULL).astype(np.float32)
                h, sv, vv = hsv[..., 0] * 360 / 256, hsv[..., 1] / 255, hsv[..., 2] / 255
                lo, hi = pt.get("hue", [0, 360])
                sel &= ((h >= lo) & (h <= hi)) if lo <= hi else ((h >= lo) | (h <= hi))
                sel &= (sv >= pt.get("sat", [0, 1])[0]) & (sv <= pt.get("sat", [0, 1])[1])
                sel &= (vv >= pt.get("val", [0, 1])[0]) & (vv <= pt.get("val", [0, 1])[1])
            qa[sel] = px.HEX(pt["to"])
    for src, dst, tol in cspec.get("recolor", []):
        qa[np.abs(qa - np.int16(px.HEX(src))).max(-1) <= tol] = px.HEX(dst)
    return Image.fromarray(qa.astype(np.uint8))


def save_jpg(img, path):
    img.convert("RGB").save(path, quality=95, subsampling=0)


def from_figure(spec):
    """A new card picture straight from a figure (specs/cards-batch-N.json "from_fig": fig,
    crop and the structure's outline in figure px), for cards whose shipped picture was a code
    scene. Returns the crop and a filled marker the same size."""
    fig = Image.open(os.path.join(REPO, "figs", spec["fig"] + ".jpg")).convert("RGB")
    x0, y0, x1, y1 = spec["crop"]
    q = fig.crop((x0, y0, x1, y1))
    m = Image.new("RGBA", q.size, (0, 0, 0, 0))
    for poly in spec.get("markers") or [spec["marker"]]:       # "markers": a pair (both menisci)
        ImageDraw.Draw(m).polygon([(x - x0, y - y0) for x, y in poly], fill=HILITE + (spec.get("alpha", 150),))
    if spec.get("trim"):          # the tint stops at the drawing's own edge, never on blank paper
        white = (np.asarray(q.convert("RGB")).min(-1) > 240).astype(np.uint8)
        n, cc = cv2.connectedComponents(white, connectivity=4)
        rim = np.unique(np.concatenate([cc[0], cc[-1], cc[:, 0], cc[:, -1]]))
        ma = np.array(m)
        ma[np.isin(cc, rim[rim > 0])] = 0
        m = Image.fromarray(ma)
    if spec.get("match"):         # [[r,g,b],tol,grow]: inside the outline, tint only that colour
        rgb, tol, grow = spec["match"]
        # "match_clean": match on the label-free art, so leader lines leave no stripes in the tint
        art = keep_art.clean(spec.get("keep_key", spec["fig"]))[y0:y1, x0:x1] if spec.get("match_clean") else np.asarray(q)
        hit = (np.abs(art.astype(np.int16) - np.int16(rgb)).max(-1) <= tol).astype(np.uint8)
        if grow:
            hit = cv2.dilate(hit, np.ones((2 * grow + 1,) * 2, np.uint8))
        ma = np.array(m)
        ma[hit == 0] = 0
        m = Image.fromarray(ma)
    return q, m


def build(cid, names, rev, out):
    cspec = load_specs("cards").get(cid, {})
    if cspec.get("from_fig"):
        q, m = from_figure(cspec["from_fig"])
        FIGS[cid] = cspec["from_fig"]["fig"]
        cspec = dict(cspec, fig_box=cspec["from_fig"]["crop"])
    else:
        q = Image.open(io.BytesIO(git_bytes(rev, f"figs/id/{cid}-q.jpg"))).convert("RGB")
        m = Image.open(io.BytesIO(git_bytes(rev, f"figs/id/{cid}-m.png"))).convert("RGBA")
    # every picture comes out 720 px on its long side (art 240 px, scaled 3x)
    k = 720 / max(q.size)
    if abs(k - 1) > 1e-3:
        size = (round(q.width * k), round(q.height * k))
        q = q.resize(size, Image.LANCZOS)
        m = m.resize(size, Image.BILINEAR)
    leaders = not os.path.exists(os.path.join(REPO, "tools/diagrams/report.json")) or \
        cid not in json.load(open(os.path.join(REPO, "tools/diagrams/report.json")))
    fig = FIGS.get(cid)
    if fig and os.path.exists(os.path.join(REPO, "figs", fig + ".jpg")):
        qa = np.asarray(q)
        M = None if cspec.get("from_fig") else \
            rs.locate(qa, np.asarray(Image.open(os.path.join(REPO, "figs", fig + ".jpg")).convert("RGB")))
        box = cspec.get("fig_box") or load_specs("locate").get(cid)
        if M is None and box:                          # hand-found crop (figure px) when locate fails
            x0, y0, x1, y1 = box
            sx, sy = qa.shape[1] / (x1 - x0), qa.shape[0] / (y1 - y0)
            M = np.float32([[sx, 0, -x0 * sx], [0, sy, -y0 * sy]])
        if M is not None:      # redraw from the label-free figure, in exactly the shipped crop
            cf = clean_figure(fig)
            qa = cv2.warpAffine(cf, M, (qa.shape[1], qa.shape[0]), flags=cv2.INTER_LINEAR,
                                borderValue=(255, 255, 255))
            leaders = False
        RESTORED[cid] = M is not None
        if M is not None:
            line_k = max(5, int(round(5 * float(np.hypot(*M[0, :2])))) | 1)
        q = Image.fromarray(np.ascontiguousarray(qa))
    line_k = locals().get("line_k", 5)
    q = hand_colours(q, cspec, locals().get("M"))
    people = fig in PEOPLE if fig else cid.rsplit("-", 1)[0] in PEOPLE_DECKS
    fo = dict(load_specs("figures").get(fig, {}) if fig else {})
    fo.update({k: v for k, v in load_specs("answer").get(cid, {}).items() if k in ("dark_v", "line_thresh")})
    small, big = px.pixelize(q, F, F, leaders=leaders, flat_skin=people, line_k=line_k,
                             dark_v=fo.get("dark_v", 0.48), line_thresh=fo.get("line_thresh", 14),
                             force=[tuple(f) for f in fo.get("force", [])], inner=fo.get("inner", False))
    q_art = px.to_rgb(small)
    ff = cspec.get("from_fig") or {}
    if ff.get("keep"):
        q_art = keep_art.art(ff.get("keep_key", ff["fig"]), ff["crop"], (q_art.shape[1], q_art.shape[0]), px.OUTLINE, px.BG)
    mask, alpha = snap_mask(m)
    mask = mask[:q_art.shape[0], :q_art.shape[1]]
    mv = load_specs("answer").get(cid, {}).get("move")
    if mv and locals().get("M") is not None:   # a shipped marker on the wrong structure: move it (fig px)
        tx, ty = (np.float32(mv) @ M[:, :2].T + M[:, 2]) / F
        ys, xs = np.nonzero(mask)
        dx, dy = int(round(tx - xs.mean())), int(round(ty - ys.mean()))
        mask = np.roll(np.roll(mask, dy, 0), dx, 1)
    if cid.rsplit("-", 1)[0] in REGION_DECKS:
        reg = region_mask(small, mask, cid, M=locals().get("M"))
        if reg is not None:
            mask = reg
    # marker overlay on the same grid
    mo = np.zeros(mask.shape + (4,), np.uint8)
    if cid.rsplit("-", 1)[0] in REGION_DECKS:          # painted area: see-through fill, solid rim
        inner = cv2.erode(mask.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
        mo[mask] = HILITE_DARK + (255,)
        mo[inner] = HILITE + (165,)
    else:
        mo[mask] = HILITE + (alpha,)
    m_new = Image.fromarray(mo, "RGBA").resize((mask.shape[1] * F, mask.shape[0] * F), Image.NEAREST)
    q_art, ctx = add_context(q_art, fig, locals().get("M"), cid)
    CONTEXT_LOG[cid] = ctx
    for corner, text in ff.get("cues", {}).items():    # direction cues on from_fig cards
        q_art = draw_cue(q_art, corner, text)
        ctx.append(text)
    big = Image.fromarray(q_art).resize((q_art.shape[1] * F, q_art.shape[0] * F), Image.NEAREST)
    a_art = answer_art(q_art, mask, names.get(cid, cid), cspec.get("dot"), cspec.get("plate"),
                       cspec.get("dot_free", False),
                       snap=load_specs("answer").get(cid, {}).get("snap", False))
    a_new = a_art.resize((a_art.width * F, a_art.height * F), Image.NEAREST)
    W, H = q.size
    pad = lambda im, mode, fill: _pad(im, (W, H), mode, fill)
    save_jpg(pad(big, "RGB", px.BG), os.path.join(out, f"{cid}-q.jpg"))
    pad(m_new, "RGBA", (0, 0, 0, 0)).save(os.path.join(out, f"{cid}-m.png"))
    save_jpg(pad(a_new, "RGB", px.BG), os.path.join(out, f"{cid}-a.jpg"))


def _pad(im, size, mode, fill):
    if im.size == size:
        return im
    c = Image.new(mode, size, fill)
    c.paste(im, (0, 0))
    return c


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cards")
    ap.add_argument("--batch")
    ap.add_argument("--rev", default=BASE_REV)
    ap.add_argument("--out", default=os.path.join(REPO, "figs/id"))
    a = ap.parse_args()
    if a.batch:
        ids = json.load(open(os.path.join(HERE, "batches.json")))[a.batch]["cards"]
    else:
        ids = a.cards.split(",")
    ensure_rev(a.rev)
    names = card_names()
    os.makedirs(a.out, exist_ok=True)
    REPORT = os.path.join(HERE, "reports", f"cards-batch-{a.batch}.json" if a.batch else "cards-manual.json")
    report = json.load(open(REPORT)) if os.path.exists(REPORT) else {}
    for cid in ids:
        build(cid, names, a.rev, a.out)
        if os.path.abspath(a.out) == os.path.abspath(os.path.join(REPO, "figs/id")):
            report[cid] = {"status": "ok", "kind": "pixel", "from": a.rev,
                           "restored": bool(RESTORED.get(cid)), "style": "pixel 1.1.0"}
        print("ok", cid)
    json.dump(report, open(REPORT, "w"), indent=1, sort_keys=True)
    if REGION_LOG:
        print("regions:", json.dumps(REGION_LOG))


if __name__ == "__main__":
    main()
