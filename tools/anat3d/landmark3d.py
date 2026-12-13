"""Landmark pictures from BodyParts3D, v1.0.0: paint part of a bone blue in the render.

Andrew (2026-12-13) wanted bone features shown on the 3D model instead of textbook line drawings: render the
bone, then paint just the feature (a fossa, a tubercle, a joint surface) in the highlight blue.

A landmark spec (tools/anat3d/landmarks.json, keyed by card id):
    {"bones": ["right scapula"],          # exact BodyParts3D names drawn and framed
     "ctx": ["right clavicle"],           # optional neighbours drawn in bone colour, not framed
     "view": [180, 6],                    # azimuth, elevation (same convention as pipeline.rot)
     "seeds": [[u, v, r_mm], ...],        # pixels in the 720 px pick render; paint faces within r_mm
     "paths": [{"pts": [[u, v], ...], "r": r_mm}],   # optional strips (ridges, lines, borders)
     "near": [{"mesh": "right subscapularis", "d": 2, "r": 8}],   # optional: where a muscle attaches
     "whole": ["right lunate"],           # optional: paint a whole bone (listed in bones or ctx)
     "touch": [{"a": "right clavicle", "b": "right scapula", "d": 4}],   # optional: a joint's two surfaces
     "angle": 60,                         # optional: only faces whose normal is within this of the seed's
     "zoom": 1.0, "focus": [u, v]}        # optional framing: zoom in around pixel (u, v) of the unzoomed render
The paint spreads over the surface from each seed (shortest path over the mesh), so a fossa stays a fossa and does
not leak through the bone to the other side.

    python3 tools/anat3d/landmark3d.py --data <BodyParts3D_data> --pick ch8-pect-7   # grid render to choose seeds
    python3 tools/anat3d/landmark3d.py --data <BodyParts3D_data> --cards ch8-pect-7  # write figs/id files

Credit: BodyParts3D (c) The Database Center for Life Science, CC BY-SA 2.1 Japan.
"""
import argparse, heapq, json, os, sys
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE))
from anat3d.render import BONE, HIGHLIGHT, read_stl  # noqa: E402
from anat3d.pipeline import rot  # noqa: E402

SPECS = os.path.join(HERE, "landmarks.json")
SIZE = 720


class Bones:
    def __init__(self, data_dir):
        self.dir = data_dir
        self.by_name = {}
        for line in open(os.path.join(data_dir, "parts_list_e.txt"), encoding="utf-8"):
            p = line.rstrip("\n").split("\t")
            if len(p) == 2 and os.path.exists(os.path.join(data_dir, "stl", p[0] + ".stl")):
                self.by_name.setdefault(p[1].strip().lower(), p[0])
        self._m = {}

    def mesh(self, name):
        bp = self.by_name[name.lower()]
        if bp not in self._m:
            self._m[bp] = read_stl(os.path.join(self.dir, "stl", bp + ".stl"))
        return self._m[bp]


def adjacency(T):
    """Face neighbours through shared vertices (STL stores loose triangles, so weld by rounding)."""
    v = np.round(T.reshape(-1, 3), 3)
    _, vid = np.unique(v, axis=0, return_inverse=True)
    vid = vid.reshape(-1, 3)
    vf = {}
    for f, tri in enumerate(vid):
        for x in tri:
            vf.setdefault(int(x), []).append(f)
    nb = [set() for _ in range(len(T))]
    for fs in vf.values():
        for f in fs:
            nb[f].update(fs)
    return [list(s - {i}) for i, s in enumerate(nb)]


def subdivide(T, maxlen):
    """Split triangles with an edge longer than maxlen mm into four (up to 3 rounds), so paint edges stay smooth
    when zoomed in on a low-poly part of a mesh."""
    for _ in range(3):
        e = np.max(np.linalg.norm(T - np.roll(T, 1, axis=1), axis=2), axis=1)
        big = e > maxlen
        if not big.any():
            break
        a, b, c = T[big, 0], T[big, 1], T[big, 2]
        ab, bc, ca = (a + b) / 2, (b + c) / 2, (c + a) / 2
        new = np.concatenate([np.stack(x, 1) for x in ((a, ab, ca), (ab, b, bc), (ca, bc, c), (ab, bc, ca))])
        T = np.concatenate([T[~big], new])
    return T


def setup(bones, spec):
    R = rot(*spec["view"])
    tgt = [bones.mesh(n) @ R.T for n in spec["bones"]]
    ctx = [bones.mesh(n) @ R.T for n in spec.get("ctx", [])]
    P = np.concatenate(tgt).reshape(-1, 3)
    lo, hi = P.min(0), P.max(0)
    S0 = max(hi[0] - lo[0], hi[2] - lo[2]) * 1.12
    cx, cz = (lo[0] + hi[0]) / 2, (lo[2] + hi[2]) / 2
    fu, fv = spec.get("focus", [SIZE / 2, SIZE / 2])   # centre, in pixels of the unzoomed render
    cx += (fu - SIZE / 2) / SIZE * S0
    cz -= (fv - SIZE / 2) / SIZE * S0
    S = S0 / spec.get("zoom", 1.0)
    fine = S / 260                                          # about 3 px at 720 px: smooth paint edges
    half = S * 0.62                                         # drop triangles well outside the picture first

    def inframe(t):
        c = t.mean(1)
        return t[(np.abs(c[:, 0] - cx) < half) & (np.abs(c[:, 2] - cz) < half)]
    tgt = [subdivide(inframe(t), fine) for t in tgt]
    ctx = [inframe(t) for t in ctx]
    T = np.concatenate(tgt + ctx)
    ntgt = sum(len(t) for t in tgt)
    off, spans = 0, {}
    for n, t in zip(list(spec["bones"]) + list(spec.get("ctx", [])), tgt + ctx):
        spans[n] = (off, off + len(t))
        off += len(t)
    spec["_spans"] = spans
    return T, ntgt, (cx, cz, S)


def project(T, frame, N):
    cx, cz, S = frame
    sc = N / S
    px = (T[:, :, 0] - cx) * sc + N / 2
    py = N / 2 - (T[:, :, 2] - cz) * sc
    return np.stack([px, py], -1)


def draw(T, frame, N, colors=None):
    """colors (F,3) -> shaded RGB; None -> face-id map (index+1, 0 = background)."""
    P = project(T, frame, N)
    keep = (P[:, :, 0].max(1) > -2) & (P[:, :, 0].min(1) < N + 2) & (P[:, :, 1].max(1) > -2) & (P[:, :, 1].min(1) < N + 2)
    idx = np.nonzero(keep)[0]
    order = idx[np.argsort(-T[idx, :, 1].mean(1))]
    Pi = P.astype(np.int32)
    if colors is None:
        can = np.zeros((N, N, 3), np.uint8)
        for i in order:
            v = int(i) + 1
            cv2.fillConvexPoly(can, Pi[i], (v & 255, (v >> 8) & 255, v >> 16))
        return can[:, :, 0].astype(np.int64) | (can[:, :, 1].astype(np.int64) << 8) | (can[:, :, 2].astype(np.int64) << 16)
    nrm = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])
    nrm /= np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-9
    # headlight plus a soft key light from the upper left, so fossae and ridges read on a phone
    key = np.array([-0.45, -0.55, 0.70], np.float32)
    key /= np.linalg.norm(key)
    face = np.where((nrm[:, 1] > 0)[:, None], -nrm, nrm)      # turn every normal toward the camera (-y)
    shade = 0.22 + 0.50 * np.abs(nrm[:, 1]) + 0.33 * np.clip(face @ key, 0, 1)
    C = np.clip(colors * shade[:, None], 0, 255).astype(np.uint8)
    can = np.full((N, N, 3), 255, np.uint8)
    for i in order:
        cv2.fillConvexPoly(can, Pi[i], (int(C[i, 0]), int(C[i, 1]), int(C[i, 2])))
    return can


def paint(T, ntgt, frame, spec):
    """Faces to paint: grow over the surface from each seed face up to its radius."""
    idm = draw(T, frame, SIZE)
    cen = T.mean(1)
    nrm = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])
    nrm /= np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-9
    out = np.zeros(len(T), bool)
    seeds = list(spec.get("seeds", []))
    for path in spec.get("paths", []):          # [[u,v],...] + radius: paint a strip along a ridge or line
        pts, r = path["pts"], path["r"]
        for (u0, v0), (u1, v1) in zip(pts, pts[1:]):
            n = max(1, int(np.hypot(u1 - u0, v1 - v0) / 6))
            seeds += [[u0 + (u1 - u0) * t / n, v0 + (v1 - v0) * t / n, r] for t in range(n + 1)]
    nb = adjacency(T) if (seeds or spec.get("near")) else None
    cosmax = np.cos(np.radians(spec["angle"])) if spec.get("angle") else None
    starts = []
    ys, xs = np.nonzero(idm > 0)
    for u, v, r in seeds:
        u, v = int(round(u)), int(round(v))
        f0 = int(idm[min(max(v, 0), SIZE - 1), min(max(u, 0), SIZE - 1)]) - 1
        if f0 < 0:                             # just off the edge: snap to the nearest bone pixel within 10 px
            k = int(np.argmin((xs - u) ** 2 + (ys - v) ** 2))
            if (xs[k] - u) ** 2 + (ys[k] - v) ** 2 > 100:
                raise ValueError(f"seed ({u},{v}) is on the background")
            f0 = int(idm[ys[k], xs[k]]) - 1
        starts.append((f0, r))
    for nr in spec.get("near", []):            # where a muscle attaches: faces within d mm of its mesh
        from scipy.spatial import cKDTree
        R = rot(*spec["view"])
        M = spec["_bones"].mesh(nr["mesh"]) @ R.T
        dd, _ = cKDTree(M.reshape(-1, 3)).query(cen[:ntgt])
        hit = np.nonzero(dd < nr.get("d", 2.0))[0]
        if not len(hit):
            raise ValueError(f"{nr['mesh']} does not touch the bone")
        if "lowest" in nr:                     # keep only the lowest share of the contact (e.g. a tuberosity)
            z = cen[hit, 2]
            hit = hit[z <= np.quantile(z, nr["lowest"])]
        if "r" in nr:                          # a disc of radius r around the middle of the contact
            mid = cen[hit].mean(0)
            starts.append((int(hit[np.argmin(np.linalg.norm(cen[hit] - mid, axis=1))]), nr["r"]))
        else:
            out[hit] = True
    for n in spec.get("whole", []):            # a whole small bone (a carpal) among its neighbours
        a0, a1 = spec["_spans"][n]
        out[a0:a1] = True
    for tc in spec.get("touch", []):           # a joint: faces of each bone within d mm of the other bone
        from scipy.spatial import cKDTree
        (a0, a1), (b0, b1) = spec["_spans"][tc["a"]], spec["_spans"][tc["b"]]
        da, _ = cKDTree(cen[b0:b1]).query(cen[a0:a1])
        db, _ = cKDTree(cen[a0:a1]).query(cen[b0:b1])
        out[a0:a1] |= da < tc.get("d", 4.0)
        out[b0:b1] |= db < tc.get("d", 4.0)
    for f0, r in starts:
        n0 = nrm[f0]
        dist = {f0: 0.0}
        hq = [(0.0, f0)]
        while hq:
            d, f = heapq.heappop(hq)
            if d > dist.get(f, 1e18):
                continue
            out[f] = True
            for g in nb[f]:
                if cosmax is not None and abs(float(nrm[g] @ n0)) < cosmax:
                    continue
                nd = d + float(np.linalg.norm(cen[g] - cen[f]))
                if nd <= r and nd < dist.get(g, 1e18):
                    dist[g] = nd
                    heapq.heappush(hq, (nd, g))
    return out


def render(bones, cid, spec, name, out_dir):
    from idimg import highlight
    spec = dict(spec, _bones=bones)
    T, ntgt, frame = setup(bones, spec)
    sel = paint(T, ntgt, frame, spec)
    cols = np.tile(np.array(BONE, np.float32), (len(T), 1))
    cols[sel] = HIGHLIGHT
    big = draw(T, frame, SIZE * 2, cols)
    img = cv2.resize(big, (SIZE, SIZE), interpolation=cv2.INTER_AREA)
    idm = draw(T, frame, SIZE)
    mask = np.zeros_like(idm, bool)
    vis = idm > 0
    mask[vis] = sel[idm[vis] - 1]
    frac = float(mask.mean())
    if frac < 0.001:
        return {"status": "fail", "reason": f"painted area not visible ({frac:.4f})"}
    m8 = cv2.GaussianBlur((mask * 255).astype(np.uint8), (0, 0), 0.8)
    ys, xs = np.nonzero(mask)
    k = int(np.argmin((ys - ys.mean()) ** 2 + (xs - xs.mean()) ** 2))
    pan = Image.fromarray(img)
    mimg = Image.fromarray(m8, "L")
    rgba = Image.new("RGBA", pan.size, HIGHLIGHT + (0,))
    rgba.putalpha(mimg)
    ans = highlight.answer_image(pan, mimg, "blob", name, (int(xs[k]), int(ys[k])))
    base = os.path.join(out_dir, cid)
    pan.save(base + "-q.jpg", quality=86, optimize=True)
    rgba.save(base + "-m.png", optimize=True)
    ans.convert("RGB").save(base + "-a.jpg", quality=86, optimize=True)
    return {"status": "ok", "kind": "landmark", "view": list(spec["view"]), "frac": round(frac, 4)}


def pick_sheet(bones, spec, out):
    """Plain render with a 50 px grid (in pick-render pixels) for choosing seeds."""
    T, ntgt, frame = setup(bones, spec)
    cols = np.tile(np.array(BONE, np.float32), (len(T), 1))
    cols[ntgt:] = (200, 200, 205)
    img = Image.fromarray(cv2.resize(draw(T, frame, SIZE * 2, cols), (SIZE, SIZE), interpolation=cv2.INTER_AREA))
    d = ImageDraw.Draw(img, "RGBA")
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 12)
    for x in range(0, SIZE, 50):
        d.line([(x, 0), (x, SIZE)], fill=(255, 0, 0, 150 if x % 100 == 0 else 60))
        d.line([(0, x), (SIZE, x)], fill=(0, 0, 255, 150 if x % 100 == 0 else 60))
        if x % 100 == 0:
            d.text((x + 2, 2), str(x), fill=(200, 0, 0), font=f)
            d.text((2, x + 2), str(x), fill=(0, 0, 200), font=f)
    for u, v, r in spec.get("seeds", []) + [p + [0] for q in spec.get("paths", []) for p in q["pts"]]:
        d.ellipse((u - 4, v - 4, u + 4, v + 4), outline=(0, 160, 0), width=2)
    img.save(out, quality=88)


def load_specs():
    return json.load(open(SPECS)) if os.path.exists(SPECS) else {}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--cards", help="card ids to build (default: all in landmarks.json)")
    ap.add_argument("--pick", help="card id: write a grid render to /tmp/pick-<id>.jpg")
    ap.add_argument("--pickspec", help='name=JSON spec: grid render of any spec to /tmp/pick-<name>.jpg')
    ap.add_argument("--out", default=os.path.join(REPO, "figs", "id"))
    a = ap.parse_args()
    bones = Bones(a.data)
    specs = load_specs()
    if a.pickspec:
        name, js = a.pickspec.split("=", 1)
        pick_sheet(bones, json.loads(js), f"/tmp/pick-{name}.jpg")
        print(f"/tmp/pick-{name}.jpg")
        return
    if a.pick:
        out = f"/tmp/pick-{a.pick}.jpg"
        pick_sheet(bones, specs[a.pick], out)
        print(out)
        return
    from idimg import build
    names = {c["card"]: c["name"] for c in build.read_cards()}
    want = a.cards.split(",") if a.cards else list(specs)
    rep = {}
    for cid in want:
        try:
            rep[cid] = render(bones, cid, specs[cid], names[cid], a.out)
        except Exception as e:  # report and keep going
            rep[cid] = {"status": "fail", "reason": repr(e)}
        print(cid, rep[cid])
    path = os.path.join(HERE, "report-landmarks.json")
    old = json.load(open(path)) if os.path.exists(path) else {}
    old.update(rep)
    json.dump(old, open(path, "w"), indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
