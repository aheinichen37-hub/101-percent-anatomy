"""Pixel-art converter for 101% Anatomy pictures (pixel style v1.1.0). Version 1.0.0.

Turns a drawing (an OpenStax figure crop or a code-drawn diagram) into flat pixel art:
hue families with 3 tones each, majority-vote downsampling, a 1-px dark outline wherever a
shape meets the background, thin grey leader lines dropped, nearest-neighbour scale-up.
The drawing's shapes and proportions are kept exactly; only the rendering changes.
"""
import cv2
import numpy as np
from PIL import Image

OUTLINE = (0x24, 0x16, 0x26)
BG = (0xfb, 0xf7, 0xef)
HEX = lambda s: tuple(int(s[i:i + 2], 16) for i in (1, 3, 5))

# family -> (dark, mid, light). First six come from style v1.1.0; the rest are additions
# for figures the heart didn't need (skin, nerves, organs), proposed as style v1.2.0.
FAMILIES = {
    "blue":   ["#2f4c99", "#4a6fc4", "#7c9ae0"],
    "red":    ["#9c1b2c", "#d22f3d", "#ef6a62"],
    "muscle": ["#9a3544", "#c24e55", "#df7a6f"],
    "rim":    ["#c97b86", "#e3a0a4", "#f3c6c4"],
    "cream":  ["#d8c48a", "#ead79c", "#f7e7b4"],
    "hilite": ["#1f9fd0", "#4fd4ff", "#a6ecff"],   # the app's answer colour, kept distinct
    "skin":   ["#7a4a2e", "#a8714a", "#d39b6f"],
    "hair":   ["#3b2a26", "#5c4038", "#7e5a48"],
    "yellow": ["#c99a1e", "#ecc33f", "#f7e08a"],
    "green":  ["#3f7d4a", "#68a65a", "#a8d48a"],
    "purple": ["#5b3a7a", "#8a63b0", "#bba3d9"],
    "bone":   ["#b9ad97", "#d9cfbb", "#efe9dc"],
    "grey":   ["#6d6670", "#9e97a0", "#cfc9cf"],
}
NAMES = list(FAMILIES)
PALETTE = [BG, OUTLINE] + [HEX(c) for f in NAMES for c in FAMILIES[f]]
LBG, LOUT = 0, 1
GREY_IDS = {2 + 3 * NAMES.index("grey") + t for t in range(3)}


def _lab_L(rgb):
    a = np.uint8([[rgb]])
    return float(cv2.cvtColor(a, cv2.COLOR_RGB2LAB)[0, 0, 0])


TONE_L = {f: [_lab_L(HEX(c)) for c in FAMILIES[f]] for f in NAMES}


def classify(rgb, dark_v=0.48, force=()):
    """Label every pixel: 0 background, 1 outline, 2.. family*3+tone. dark_v: below this value
    (and unsaturated) a pixel is outline ink; figures with dark skin set it lower per figure
    (specs/figures*.json "dark_v") so the skin is not read as ink."""
    hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV_FULL).astype(np.float32)
    h = hsv[..., 0] * 360 / 256
    s = hsv[..., 1] / 255
    v = hsv[..., 2] / 255
    L = cv2.cvtColor(rgb, cv2.COLOR_RGB2LAB)[..., 0].astype(np.float32)
    fam = np.full(rgb.shape[:2], -1, np.int32)

    def put(mask, name):
        fam[(fam == -1) & mask] = NAMES.index(name)

    lab = np.zeros(rgb.shape[:2], np.int32)
    bg = (v > 0.95) & (s < 0.05)
    dark = ((v < dark_v) & (s < 0.50)) | (v < 0.25)
    low = s < 0.16
    r, g, b = [rgb[..., i].astype(np.int32) for i in range(3)]
    bg_pre = ((v > 0.95) & (s < 0.05)) | ((v < dark_v) & (s < 0.50)) | (v < 0.25)
    if force:                     # per-figure: colours near a reference hue (a*b*) take one family
        labf = cv2.cvtColor(rgb, cv2.COLOR_RGB2LAB).astype(np.float32)
        for ref, name, tol in force:
            rl = ([0] + list(ref)) if len(ref) == 2 else \
                cv2.cvtColor(np.uint8([[ref]]), cv2.COLOR_RGB2LAB)[0, 0].astype(np.float32)   # (a, b) or RGB
            dab = np.hypot(labf[..., 1] - rl[1], labf[..., 2] - rl[2])
            put((dab < tol) & ~bg_pre, name)
    put(low & (r - b > 6) & (v > 0.72), "bone")
    put(low | (s < 0.10), "grey")
    put((h >= 170) & (h < 205) & (s > 0.45), "hilite")
    put((h >= 165) & (h < 255) & (s > 0.10), "blue")
    put((h >= 255) & (h < 325), "purple")
    put((h >= 70) & (h < 170), "green")
    put((h >= 46) & (h < 70), "yellow")
    redish = (h >= 325) | (h < 14)
    put(redish & (v > 0.80) & (s < 0.42), "rim")
    put(redish & (s > 0.62) & (v > 0.45), "red")
    put(redish, "muscle")
    orange = (h >= 14) & (h < 46)
    put(orange & (v > 0.86) & (s < 0.40) & (h > 36), "cream")
    put(orange & (v > 0.86) & (s < 0.16), "rim")
    put(orange & (v < 0.42), "hair")
    put(orange, "skin")
    put(np.ones_like(bg), "grey")
    for i, f in enumerate(NAMES):
        m = fam == i
        if not m.any():
            continue
        tl = np.array(TONE_L[f], np.float32)
        tone = np.abs(L[m][:, None] - tl[None, :]).argmin(1)
        lab[m] = 2 + 3 * i + tone
    lab[dark] = LOUT
    lab[bg] = LBG
    return lab


def downsample(lab, f, outline_share=0.22):
    """Majority vote per f x f block; dark outline wins if it fills outline_share of the block."""
    H, W = lab.shape
    H2, W2 = H // f, W // f
    blk = lab[:H2 * f, :W2 * f].reshape(H2, f, W2, f).transpose(0, 2, 1, 3).reshape(H2, W2, f * f)
    K = len(PALETTE)
    counts = np.zeros((H2, W2, K), np.int32)
    for k in range(K):
        counts[..., k] = (blk == k).sum(-1)
    out = counts.argmax(-1)
    out[counts[..., LOUT] >= outline_share * f * f] = LOUT
    return out


def drop_thin_grey(small):
    """Leader lines and stray specks: thin grey (or outline) strokes floating on the background."""
    for ids in (GREY_IDS, {LOUT}):
        m = np.isin(small, list(ids)).astype(np.uint8)
        n, cc, stats, _ = cv2.connectedComponentsWithStats(m, connectivity=8)
        opened = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
        bgnb = cv2.dilate((small == LBG).astype(np.uint8), np.ones((3, 3), np.uint8))
        for c in range(1, n):
            comp = cc == c
            thick = opened[comp].sum()
            touches_bg = bgnb[comp].mean()
            if (thick < 3 and touches_bg > 0.6) or stats[c, cv2.CC_STAT_AREA] < 3:
                small[comp] = LBG
    return small


def despeckle(small, rounds=1):
    """Single pixels unlike all 4 neighbours take the neighbours' majority (no anti-alias dust)."""
    for _ in range(rounds):
        p = np.pad(small, 1, mode="edge")
        nb = np.stack([p[:-2, 1:-1], p[2:, 1:-1], p[1:-1, :-2], p[1:-1, 2:]], -1)
        lonely = (nb != small[..., None]).all(-1) & (small != LOUT)
        if not lonely.any():
            break
        for y, x in zip(*np.nonzero(lonely)):
            vals, cnt = np.unique(nb[y, x], return_counts=True)
            small[y, x] = vals[cnt.argmax()]
    return small


def family(small):
    f = (small - 2) // 3
    f[small < 2] = -1 - small[small < 2]      # bg -> -1, outline -> -2
    return f


def merge_small(small, min_area=5):
    """Family patches smaller than min_area take the most common family around them."""
    fam = family(small)
    for fi in np.unique(fam):
        if fi < 0:
            continue
        m = (fam == fi).astype(np.uint8)
        n, cc, st, _ = cv2.connectedComponentsWithStats(m, connectivity=4)
        for c in range(1, n):
            if st[c, cv2.CC_STAT_AREA] >= min_area:
                continue
            comp = (cc == c)
            ring = cv2.dilate(comp.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & ~comp
            vals = small[ring]
            vals = vals[vals != LOUT]
            if len(vals) == 0:
                continue
            v, k = np.unique(vals, return_counts=True)
            small[comp] = v[k.argmax()]
    return small


def smooth_tones(small):
    """Within one family, each pixel takes its 3x3 neighbourhood's most common tone."""
    fam = family(small)
    out = small.copy()
    H, W = small.shape
    p = np.pad(small, 1, mode="edge")
    stack = np.stack([p[dy:dy + H, dx:dx + W] for dy in range(3) for dx in range(3)], -1)
    for t in range(3):
        pass
    tone = np.where(small >= 2, (small - 2) % 3, -1)
    for y, x in zip(*np.nonzero(small >= 2)):
        nb = stack[y, x]
        same = nb[(nb >= 2) & ((nb - 2) // 3 == fam[y, x])]
        if len(same) >= 5:
            v, k = np.unique(same, return_counts=True)
            out[y, x] = v[k.argmax()]
    return out


def inner_outline(small):
    """Dark line where two colour families meet (style: an outline around every shape)."""
    fam = family(small)
    H, W = small.shape
    edge = np.zeros_like(small, bool)
    for dy, dx in ((0, 1), (1, 0)):
        a = fam[:H - dy, :W - dx]
        b = fam[dy:, dx:]
        diff = (a != b) & (a >= 0) & (b >= 0)
        edge[:H - dy, :W - dx] |= diff
    small[edge] = LOUT
    return small


def add_outline(small):
    """1-px outline on the shape side wherever a shape touches the background."""
    shape = small != LBG
    bgm = (~shape).astype(np.uint8)
    touch = cv2.dilate(bgm, np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], np.uint8)) > 0
    small[shape & touch] = LOUT
    return small


CURRENT = list(PALETTE)       # palette of the last picture (skin tones adapt per picture)


def adapt_skin(rgb, lab):
    """Skin keeps the figure's own skin tone: its 3 shades are the figure's skin colours,
    clustered by lightness, instead of one fixed brown (OpenStax draws many skin tones)."""
    global CURRENT
    CURRENT = list(PALETTE)
    base = 2 + 3 * NAMES.index("skin")
    m = (lab >= base) & (lab < base + 3)
    if m.sum() < 400:
        return
    px_ = rgb[m].astype(np.float32)
    L = cv2.cvtColor(px_[None].astype(np.uint8), cv2.COLOR_RGB2LAB)[0, :, 0].astype(np.float32)
    qs = np.percentile(L, [12, 50, 88])
    for t in range(3):
        sel = np.abs(L - qs[t]) < 6
        if sel.sum() > 20:
            CURRENT[base + t] = tuple(int(c) for c in np.median(px_[sel], 0))
    # re-assign skin pixels to the nearest of the new shades by lightness
    newL = np.array([_lab_L(CURRENT[base + t]) for t in range(3)], np.float32)
    lab[m] = base + np.abs(L[:, None] - newL[None]).argmin(1)


def flatten_skin(lab):
    """Skin is one flat shade (style 1.2.0): shading on bodies and faces read as smudges in
    pixel art, so the drawing's own lines carry the form instead (see drawn_lines)."""
    base = 2 + 3 * NAMES.index("skin")
    lab[(lab >= base) & (lab < base + 3)] = base + 1


def drawn_lines(rgb, thresh=14, min_px=14, k=5):
    """The figure's own thin dark lines (region divisions, facial features, creases): pixels
    clearly darker than their 5x5 neighbourhood, in strokes of at least min_px pixels.
    Paper-side edges are skipped; the shape outline is added later anyway."""
    gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    bh = cv2.morphologyEx(gray, cv2.MORPH_BLACKHAT, np.ones((k, k), np.uint8))
    m = (bh > thresh).astype(np.uint8)
    if k > 5:                                  # an enlarged drawing: thin its strokes back down
        m = cv2.ximgproc.thinning(m * 255) // 255 if hasattr(cv2, "ximgproc") else m
        m = cv2.dilate(m, np.ones((max(2, k // 3), max(2, k // 3)), np.uint8))
    paper = cv2.dilate((rgb.min(-1) > 235).astype(np.uint8), np.ones((5, 5), np.uint8))
    m[paper > 0] = 0
    n, cc, st, _ = cv2.connectedComponentsWithStats(m, connectivity=8)
    keep = np.zeros(n, bool)
    for c in range(1, n):
        if st[c, cv2.CC_STAT_AREA] < min_px:
            continue
        ys, xs = np.nonzero(cc[st[c, 1]:st[c, 1] + st[c, 3], st[c, 0]:st[c, 0] + st[c, 2]] == c)
        pts = np.stack([xs, ys], 1).astype(np.float32)
        pts -= pts.mean(0)
        ev = np.linalg.eigvalsh(np.cov(pts.T)) if len(pts) > 2 else np.array([0, 0])
        length = 4 * np.sqrt(max(ev[-1], 0))
        straight = ev[-1] > 60 * max(ev[0], 0.05)       # long and thin, whatever the scale
        if straight and length > 36:          # a long ruler-straight stroke: a leftover leader
            continue
        keep[c] = True
    return keep[cc]


def to_rgb(small):
    pal = np.array(CURRENT, np.uint8)
    return pal[small]


def remove_leaders(rgb, d=4, same=34):
    return leaders_and_clean(rgb, d, same)[1]


def leaders_and_clean(rgb, d=4, same=34):
    """Erase label leader lines and leftover label strokes.

    A leader is a thin dark stroke with the same colour on both sides of it; a drawn outline
    separates two different colours. Thin dark strokes come from a black-hat filter; the
    colours either side come from a median-blurred copy, which has the strokes removed.
    """
    gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    k5 = np.ones((5, 5), np.uint8)
    thin = (cv2.morphologyEx(gray, cv2.MORPH_BLACKHAT, k5) > 22) | (cv2.morphologyEx(gray, cv2.MORPH_TOPHAT, k5) > 26)
    clean = cv2.medianBlur(rgb, 7).astype(np.int32)
    H, W = gray.shape
    p = np.pad(clean, ((d, d), (d, d), (0, 0)), mode="edge")
    worst = np.zeros((H, W), np.int32)
    for dy, dx in ((0, d), (d, 0), (d, d), (d, -d)):
        a = p[d + dy:d + dy + H, d + dx:d + dx + W]
        b = p[d - dy:d - dy + H, d - dx:d - dx + W]
        worst = np.maximum(worst, np.abs(a - b).sum(-1))
    def chroma(im):
        lab = cv2.cvtColor(im, cv2.COLOR_RGB2LAB).astype(np.float32)
        return np.hypot(lab[..., 1] - 128, lab[..., 2] - 128)
    ch, cch = chroma(rgb), chroma(cv2.medianBlur(rgb, 7))
    greyer = (ch < 14) | (ch < 0.75 * cch)          # leaders are grey; drawn edges carry colour
    mask = (thin & (worst < same) & greyer).astype(np.uint8) * 255
    # second pass: long straight grey strokes that run out into the white margin, or into a
    # leader already found (chained, so a leader crossing several organs goes all the way)
    hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)
    neutral = thin & greyer
    lines = cv2.HoughLinesP(neutral.astype(np.uint8) * 255, 1, np.pi / 360, 20,
                            minLineLength=30, maxLineGap=4)
    white = cv2.erode(((hsv[..., 2] > 230) & (hsv[..., 1] < 30)).astype(np.uint8), np.ones((5, 5), np.uint8))
    segs = [] if lines is None else np.asarray(lines).reshape(-1, 4).tolist()
    done = set()
    for _ in range(4):
        anchor = white | (mask > 0)
        near = lambda x, y: 0 <= x < W and 0 <= y < H and anchor[max(0, y - 5):y + 6, max(0, x - 5):x + 6].any()
        added = False
        for n_, (x1, y1, x2, y2) in enumerate(segs):
            if n_ in done:
                continue
            L = max(1.0, ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5)
            ux, uy = (x2 - x1) / L, (y2 - y1) / L
            hit = near(x1, y1) or near(x2, y2) or any(
                near(int(sx + sg * ux * t), int(sy + sg * uy * t))
                for t in (10, 20) for sx, sy, sg in ((x2, y2, 1), (x1, y1, -1)))
            if hit:
                cv2.line(mask, (x1, y1), (x2, y2), 255, 3)
                done.add(n_)
                added = True
        if not added:
            break
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    if not mask.any():
        return mask, rgb
    return mask, cv2.inpaint(rgb, cv2.dilate(mask, np.ones((3, 3), np.uint8)), 3, cv2.INPAINT_TELEA)


def fill_cover_boxes(rgb):
    """White boxes the label build laid over text inside a drawing: inpaint them away.

    A cover box is a pure-white, nearly perfect rectangle that is surrounded by drawing
    (it touches little open background). Open background itself is left alone.
    """
    white = (rgb.min(-1) >= 251).astype(np.uint8)
    n, cc, st, _ = cv2.connectedComponentsWithStats(white, connectivity=4)
    mask = np.zeros(white.shape, np.uint8)
    H, W = white.shape
    for c in range(1, n):
        x, y, w, h, area = st[c]
        if area < 30 or w * h > 0.03 * H * W:
            continue
        if area / float(w * h) < 0.93:
            continue
        ring = np.zeros_like(mask)
        cv2.rectangle(ring, (max(0, x - 3), max(0, y - 3)), (min(W - 1, x + w + 2), min(H - 1, y + h + 2)), 1, 2)
        around = rgb[ring.astype(bool)]
        if (around.min(-1) >= 240).mean() > 0.8:
            continue                                   # sits in open background: harmless
        mask[cc == c] = 255
    if not mask.any():
        return rgb
    return cv2.inpaint(rgb, cv2.dilate(mask, np.ones((3, 3), np.uint8)), 5, cv2.INPAINT_TELEA)


def drop_islands(small, max_area=40):
    """Tiny shapes floating on the background (bits of old label text)."""
    m = (small != LBG).astype(np.uint8)
    n, cc, st, _ = cv2.connectedComponentsWithStats(m, connectivity=8)
    for c in range(1, n):
        if st[c, cv2.CC_STAT_AREA] <= max_area:
            small[cc == c] = LBG
    return small


def fill_pinholes(small, max_area=40):
    """Background specks enclosed by a shape take the shape's colour."""
    m = (small == LBG).astype(np.uint8)
    n, cc, st, _ = cv2.connectedComponentsWithStats(m, connectivity=4)
    for c in range(1, n):
        if st[c, cv2.CC_STAT_AREA] > max_area:
            continue
        comp = cc == c
        ring = cv2.dilate(comp.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & ~comp
        vals = small[ring]
        vals = vals[(vals != LBG) & (vals != LOUT)]
        if len(vals):
            v, k = np.unique(vals, return_counts=True)
            small[comp] = v[k.argmax()]
    return small


def pixelize(img, factor=3, scale=3, leaders=True, inner=False, merge=5, flat_skin=True, lines=True, line_k=5,
             dark_v=0.48, line_thresh=14, force=()):
    """PIL image in, (pixel art at art scale as label array, RGB image scaled by `scale`) out."""
    rgb = np.ascontiguousarray(np.asarray(img.convert("RGB")))
    rgb = fill_cover_boxes(rgb)
    if leaders:
        rgb = remove_leaders(rgb)
    lab = classify(rgb, dark_v, force)
    adapt_skin(rgb, lab)
    if flat_skin:
        flatten_skin(lab)
    small = downsample(lab, factor)
    if lines:
        # a drawn line takes its square if any of its pixels crosses it (style 1.2.0 fix A), so
        # thin lines stay continuous even when a whole body is squeezed into 240 squares
        lm = drawn_lines(rgb, thresh=line_thresh, k=line_k, min_px=14 * max(1, line_k // 5))
        H2, W2 = small.shape
        blk = lm[:H2 * factor, :W2 * factor].reshape(H2, factor, W2, factor).any((1, 3))
        small[blk & (small != LBG)] = LOUT
    small = drop_thin_grey(small)
    small = despeckle(small)
    small = drop_islands(small)
    small = fill_pinholes(small)
    small = merge_small(small, merge)
    small = smooth_tones(small)
    if inner:
        small = inner_outline(small)
    small = add_outline(small)
    art = Image.fromarray(to_rgb(small))
    return small, art.resize((art.width * scale, art.height * scale), Image.NEAREST)
