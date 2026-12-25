"""Keep mode (specs "from_fig": {..., "keep": true}): flat art in the figure's own colours and
strokes, for pale layered figures where the palette mapping merges or drops structures.
specs/keep.json per figure: "erase" leader lines and "wipe" label boxes, both in figure px."""
import json, os
import cv2
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))


def load(fig):
    return json.load(open(os.path.join(HERE, "specs", "keep.json")))[fig]


def strip(rgb, polylines, half):
    """Fill each leader by interpolating straight across it, so outlines that cross it carry on."""
    src = rgb.astype(np.float32)
    out = src.copy()
    h, w = rgb.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    for pts in polylines:
        for i, (a, b) in enumerate(zip(pts, pts[1:])):
            a, b = np.float32(a), np.float32(b)
            u = (b - a) / np.linalg.norm(b - a)
            if i == len(pts) - 2:
                b = b + u * 4                # the white dot at the leader's tip
            n = np.float32([-u[1], u[0]])
            t = (xx - a[0]) * u[0] + (yy - a[1]) * u[1]
            d = (xx - a[0]) * n[0] + (yy - a[1]) * n[1]
            ys, xs = np.nonzero((t >= -1) & (t <= np.linalg.norm(b - a) + 1) & (np.abs(d) <= half))
            off = d[ys, xs]
            side = []
            for s in (-(half + 1), half + 1):
                sx = np.clip(np.rint(xs + n[0] * (s - off)).astype(int), 0, w - 1)
                sy = np.clip(np.rint(ys + n[1] * (s - off)).astype(int), 0, h - 1)
                side.append(out[sy, sx])
            k = ((off + half + 1) / (2 * half + 2))[:, None]
            out[ys, xs] = side[0] * (1 - k) + side[1] * k
    return np.clip(out, 0, 255).astype(np.uint8)


def clean(fig):
    spec = load(fig)
    fig = spec.get("src", fig)          # a second treatment of one figure has its own key
    if spec.get("base") == "clean":     # start from the automatic cleaner's label-free figure
        import sys
        sys.path.insert(0, HERE)
        from clean import clean_figure
        rgb = np.ascontiguousarray(clean_figure(fig))
        if spec.get("deblack"):          # leader ends it left behind: the figure's near-black strokes
            a = np.array(Image.open(os.path.join(REPO, "figs", fig + ".jpg")).convert("RGB")).astype(np.int16)
            gray0 = cv2.cvtColor(a.astype(np.uint8), cv2.COLOR_RGB2GRAY)
            m = (gray0 < 75).astype(np.uint8) * 255
            rgb = cv2.inpaint(rgb, cv2.dilate(m, np.ones((5, 5), np.uint8)), 3, cv2.INPAINT_TELEA)
    else:
        rgb = np.array(Image.open(os.path.join(REPO, "figs", fig + ".jpg")).convert("RGB"))
    gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    line = np.zeros(gray.shape, np.uint8)
    for x1, y1, x2, y2 in spec.get("erase", []):
        cv2.line(line, (x1, y1), (x2, y2), 255, spec.get("width", 7))
    # only the leader's own (dark) ink and its soft edge, so shapes beside the hand line stay
    ink = cv2.dilate((gray < spec.get("ink", 150)).astype(np.uint8) * 255, np.ones((5, 5), np.uint8))
    rgb = cv2.inpaint(rgb, line & ink, 3, cv2.INPAINT_TELEA)
    if spec.get("strip"):                    # leader polylines drawn over the art, halo and all
        rgb = strip(rgb, spec["strip"], spec.get("strip_w", 3.6))
    if spec.get("ghost"):                    # pale grey ghosts left out on the paper
        hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)     # pale grey ghosts left out on the paper
        _, cc = cv2.connectedComponents(((hsv[..., 1] < 45) & (hsv[..., 2] > 140)).astype(np.uint8), connectivity=4)
        edge = np.unique(np.concatenate([cc[0], cc[-1], cc[:, 0], cc[:, -1]]))
        rgb[np.isin(cc, edge[edge > 0])] = 255
    for r in spec.get("redraw", []):         # a shape a leader ran along, drawn again from the figure
        pts = np.array(r["pts"], np.int32)
        if r.get("w"):
            cv2.polylines(rgb, [pts], False, r["color"], r["w"], cv2.LINE_AA)
        else:
            cv2.fillPoly(rgb, [pts], r["color"], cv2.LINE_AA)
    if spec.get("text"):                     # lettering on the art: only its dark pixels, filled in
        m = np.zeros(gray.shape, np.uint8)
        for x0, y0, x1, y1 in spec["text"]:
            m[y0:y1, x0:x1] = (cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)[y0:y1, x0:x1] < spec.get("text_ink", 190)) * 255
        rgb = cv2.inpaint(rgb, cv2.dilate(m, np.ones((3, 3), np.uint8)), 3, cv2.INPAINT_TELEA)
    if spec.get("black"):                    # [max channel, grow]: every black leader and letter,
        thr, grow = spec["black"]            # for figures whose art has no near-black of its own
        a = np.array(Image.open(os.path.join(REPO, "figs", fig + ".jpg")).convert("RGB")).max(-1)  # colour is kept
        m = cv2.dilate((a < thr).astype(np.uint8) * 255, np.ones((grow, grow), np.uint8))
        rgb = cv2.inpaint(rgb, m, 3, cv2.INPAINT_TELEA)
    for pts in spec.get("white", []):        # stray drawn curves (a body outline) painted out
        cv2.polylines(rgb, [np.array(pts, np.int32)], False, (255, 255, 255), 9)
    for pts in spec.get("poly", []):         # filled shapes painted out (a locator arrow)
        cv2.fillPoly(rgb, [np.array(pts, np.int32)], (255, 255, 255))
    for x0, y0, x1, y1 in spec.get("wipe", []):
        rgb[y0:y1, x0:x1] = 255
    for x0, y0, x1, y1, *c in spec.get("fill", []):   # one flat colour put back where a pointer was wiped
        rgb[y0:y1, x0:x1] = c
    for pts in spec.get("inpaint", []):       # a drawn pointer over the art, filled from around it
        m = np.zeros(rgb.shape[:2], np.uint8)
        cv2.fillPoly(m, [np.array(pts, np.int32)], 255)
        rgb = cv2.inpaint(rgb, m, 5, cv2.INPAINT_TELEA)
    for x0, y0, x1, y1, cx in spec.get("mirror", []):   # a symmetric drawing: its clean half, flipped
        xs = 2 * cx - np.arange(x0, x1)
        rgb[y0:y1, x0:x1] = rgb[y0:y1][:, xs].copy()
    for x0, y0, x1, y1 in spec.get("ungrey", []):   # a grey locator arrow over the drawing
        hsv = cv2.cvtColor(rgb[y0:y1, x0:x1], cv2.COLOR_RGB2HSV)
        m = np.zeros(rgb.shape[:2], np.uint8)
        m[y0:y1, x0:x1] = ((hsv[..., 1] < 22) & (hsv[..., 2] > 90) & (hsv[..., 2] < 236)) * 255
        rgb = cv2.inpaint(rgb, cv2.dilate(m, np.ones((5, 5), np.uint8)), 3, cv2.INPAINT_TELEA)
    for x0, y0, x1, y1, a in spec.get("unblend", []):  # a see-through white locator box taken off
        rgb[y0:y1, x0:x1] = np.clip((rgb[y0:y1, x0:x1] - a * 255.0) / (1 - a), 0, 255).astype(np.uint8)
    for x0, y0, x1, y1, dx in spec.get("clone", []):   # a straight edge healed from dx px along it
        rgb[y0:y1, x0:x1] = rgb[y0:y1, x0 + dx:x1 + dx].copy()
    for r in spec.get("recolor", []):         # near-identical areas told apart; the shading stays
        m = np.zeros(rgb.shape[:2], np.uint8)
        cv2.fillPoly(m, [np.array(r["poly"], np.int32)], 1)
        hit = (m > 0) & (np.abs(rgb.astype(np.int16) - np.int16(r["ref"])).max(-1) <= r.get("tol", 45))
        rgb[hit] = np.clip(rgb[hit] * (np.float32(r["to"]) / np.float32(r["ref"])), 0, 255).astype(np.uint8)
    return rgb


def art(fig, crop, size, outline, bg, colours=28):
    """size: (w, h) of the art grid."""
    spec = load(fig)
    x0, y0, x1, y1 = crop
    src = clean(fig)[y0:y1, x0:x1]
    gray = cv2.cvtColor(src, cv2.COLOR_RGB2GRAY)
    hat = cv2.morphologyEx(gray, cv2.MORPH_BLACKHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
    strong = ((gray < spec.get("dark", 105)) | ((hat > 45) & (gray < spec.get("edge", 170)))).astype(np.float32)
    soft = ((hat > 16) & (gray < 232)).astype(np.float32)
    down = lambda a: cv2.resize(a, size, interpolation=cv2.INTER_AREA)
    hsv = cv2.cvtColor(src, cv2.COLOR_RGB2HSV)
    red = None
    if spec.get("red"):       # thin coloured guide lines keep their colour
        red = (((hsv[..., 0] < 8) | (hsv[..., 0] > 172)) & (hsv[..., 1] > 110)).astype(np.float32)
        strong[red > 0] = 0
    flat = down(cv2.bilateralFilter(src, 7, 30, 5))
    q = Image.fromarray(flat).quantize(colours, method=Image.MEDIANCUT, kmeans=3, dither=Image.NONE)
    out = np.array(q.convert("RGB"))
    # soft strokes (fibres, trabeculae, layer edges): a darker tone of the colour they sit on
    s = (down(soft) > 0.34) & (cv2.cvtColor(out, cv2.COLOR_RGB2GRAY) > 90)
    out[s] = (out[s] * 0.68).astype(np.uint8)
    out[down(strong) > spec.get("cover", 0.30)] = outline
    if red is not None:
        out[down(red) > 0.12] = (0xc8, 0x3c, 0x30)
    # paper: near-white connected to the picture's edge; the drawing gets a 1px outline against it
    white = (flat.min(-1) > 244).astype(np.uint8)
    n, cc = cv2.connectedComponents(white, connectivity=4)
    edge = np.unique(np.concatenate([cc[0], cc[-1], cc[:, 0], cc[:, -1]]))
    paper = np.isin(cc, edge[edge > 0])
    # enclosed blank paper (a foramen, a gap between layers) is paper too, not a white patch
    n, cc, st, _ = cv2.connectedComponentsWithStats((flat.min(-1) > 251).astype(np.uint8), connectivity=4)
    if spec.get("holes", True):
        paper |= np.isin(cc, [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] > 40])
    rim = cv2.dilate(paper.astype(np.uint8), np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], np.uint8)).astype(bool)
    if spec.get("rim", True):        # off for line art, which has its own outlines
        out[rim & ~paper] = outline
    out[paper] = bg
    if spec.get("specks"):           # scraps standing alone on the paper (ends of erased leaders)
        _, cc, st, _ = cv2.connectedComponentsWithStats((~paper).astype(np.uint8), connectivity=8)
        out[np.isin(cc, np.nonzero(st[:, cv2.CC_STAT_AREA] < spec["specks"])[0]) & ~paper] = bg
    return out
