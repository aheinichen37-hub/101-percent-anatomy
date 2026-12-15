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
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import pixelize as px  # noqa: E402
import restore as rs  # noqa: E402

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


def answer_art(q_art, mask, name):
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
    else:
        x, y = W // 2, H // 2
        box = (x, y, x, y)
    spot = None
    for font, line, top in ((FONT, LINE, TOP), (SMALL, 7, 4)):
        lines = wrap(name, font, 150 if font is FONT else 100)
        tw = int(max(font.getlength(l) for l in lines))
        th = line * len(lines) - 2
        pw, ph = tw + 8, th + 8
        spot = place_plate(W, H, box, pw, ph)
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


def save_jpg(img, path):
    img.convert("RGB").save(path, quality=95, subsampling=0)


def build(cid, names, rev, out):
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
        qa, ok = rs.restore(np.asarray(q), np.asarray(Image.open(os.path.join(REPO, "figs", fig + ".jpg")).convert("RGB")))
        RESTORED[cid] = ok
        q = Image.fromarray(qa)
    small, big = px.pixelize(q, F, F, leaders=leaders)
    q_art = px.to_rgb(small)
    mask, alpha = snap_mask(m)
    mask = mask[:q_art.shape[0], :q_art.shape[1]]
    # marker overlay on the same grid
    mo = np.zeros(mask.shape + (4,), np.uint8)
    mo[mask] = HILITE + (alpha,)
    m_new = Image.fromarray(mo, "RGBA").resize((mask.shape[1] * F, mask.shape[0] * F), Image.NEAREST)
    a_art = answer_art(q_art, mask, names.get(cid, cid))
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


if __name__ == "__main__":
    main()
