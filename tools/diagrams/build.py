"""Render drawn diagram cards to figs/id/<card>-q.jpg, -m.png, -a.jpg. v1.0.0

    python3 tools/diagrams/build.py [--cards id,id] [--out figs/id]

Card table: CARDS below, card id -> (scene name, [regions to highlight], {scene options}).
Writes tools/diagrams/report.json (status per card), which tools/idimg/build.py and scan_pics.py treat like the
3D reports (an ok card here is not rebuilt from a textbook figure).
"""
import argparse, json, os, sys, tempfile
import numpy as np
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE))
from diagrams import svgdraw  # noqa: E402
from diagrams.scenes import SCENES  # noqa: E402
from diagrams.cards import CARDS  # noqa: E402

HIGHLIGHT = (0, 195, 255)


def render(cid, name, out_dir):
    scene, hl, opts = (CARDS[cid] + ({},))[:3]
    doc = SCENES[scene](**{k: v for k, v in opts.items() if k != "pt"})
    missing = set(hl) - doc.regions()
    if missing:
        raise ValueError(f"{scene} has no region {sorted(missing)}")
    with tempfile.TemporaryDirectory() as t:
        a, b = os.path.join(t, "q.png"), os.path.join(t, "m.png")
        svgdraw.rasterize(doc.svg(hl), a)
        svgdraw.rasterize(doc.svg(hl, mask=True), b)
        pan = Image.open(a).convert("RGB")
        m = Image.open(b).convert("L")
    m = m.filter(ImageFilter.GaussianBlur(0.8))
    arr = np.array(m) > 127
    frac = float(arr.mean())
    if frac < 0.001:
        return {"status": "fail", "reason": f"highlight not visible ({frac:.4f})"}
    ys, xs = np.nonzero(arr)
    if "pt" in opts:
        pt = opts["pt"]
    else:
        k = int(np.argmin((ys - ys.mean()) ** 2 + (xs - xs.mean()) ** 2))
        pt = (int(xs[k]), int(ys[k]))
    from idimg import highlight
    ans = highlight.answer_image(pan, m, "blob", name, pt)
    rgba = Image.new("RGBA", pan.size, HIGHLIGHT + (0,))
    rgba.putalpha(m)
    base = os.path.join(out_dir, cid)
    pan.save(base + "-q.jpg", quality=86, optimize=True)
    rgba.save(base + "-m.png", optimize=True)
    ans.convert("RGB").save(base + "-a.jpg", quality=86, optimize=True)
    return {"status": "ok", "kind": "diagram", "scene": scene, "frac": round(frac, 4)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cards")
    ap.add_argument("--out", default=os.path.join(REPO, "figs", "id"))
    a = ap.parse_args()
    from idimg import build as ib
    names = {c["card"]: c["name"] for c in ib.read_cards()}
    want = a.cards.split(",") if a.cards else list(CARDS)
    try:                                    # 4.8.0: cards redrawn as pixel art stay as they are
        sys.path.insert(0, os.path.join(REPO, "tools", "pixel"))
        from pixel_cards import pixel_cards
        pixel = set(pixel_cards())
    except (OSError, ValueError):
        pixel = set()
    if os.path.abspath(a.out) == os.path.abspath(os.path.join(REPO, "figs", "id")):
        want = [c for c in want if c not in pixel]
    rep = {}
    for cid in want:
        try:
            rep[cid] = render(cid, names[cid], a.out)
        except Exception as e:  # report and keep going
            rep[cid] = {"status": "fail", "reason": repr(e)}
        if rep[cid]["status"] != "ok":
            print(cid, rep[cid])
    path = os.path.join(HERE, "report.json")
    old = json.load(open(path)) if os.path.exists(path) else {}
    old.update(rep)
    json.dump(old, open(path, "w"), indent=1, sort_keys=True)
    print(sum(v["status"] == "ok" for v in rep.values()), "of", len(rep), "ok")


if __name__ == "__main__":
    main()
