"""Idea and multi-panel pictures for batch 4 readings (Units 5-6). Pixel style 1.2.0."""
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from build_concept import canvas, box, arrow, credit, icon, FONT, BIG, INK, GREY, FILL, EDGE  # noqa: E402,F401
import build_reading as br  # noqa: E402
from PIL import Image  # noqa: E402

F = 3


def panel(spec):
    """A labeled figure panel from build_reading, back at art scale (1/3)."""
    key = "_panel"
    br.SPECS[key] = dict(spec, _batch="4")
    with tempfile.TemporaryDirectory() as t:
        br.build(key, t, {})
        im = Image.open(os.path.join(t, key + ".png")).convert("RGB")
    del br.SPECS[key]
    im = im.resize((im.width // F, im.height // F), Image.NEAREST)
    if spec.get("blank"):            # parts of the figure that are not the point here (fig px polygons)
        from PIL import ImageDraw
        import pixelize as px
        k, m = spec.get("scale", 1.0) / F, spec.get("margin", 84)
        ox, oy = spec["crop"][:2]
        d = ImageDraw.Draw(im)
        for poly in spec["blank"]:
            d.polygon([(m + (x - ox) * k, 4 + (y - oy) * k) for x, y in poly], fill=px.BG)
    return im


def stack(panels, credit_text):
    W = max(p.width for p in panels)
    H = sum(p.height for p in panels)
    im, d = canvas(W, H)
    y = 0
    for p in panels:
        im.paste(p, ((W - p.width) // 2, y))
        y += p.height
    return credit(im, d, credit_text)


def bone_wedge():
    """ch6-cell-p1: compact bone wedge (fig 6.12) and a close-up of osteocytes in lacunae (fig 6.13)."""
    a = panel({"fig": "6.12", "crop": [185, 60, 760, 590], "scale": 1.3, "margin": 92,
               "halo": True,
               "blank": [[[185, 60], [425, 60], [425, 72], [185, 326]]],
               "spots": {"osteon": [550, 265], "lamellae": [505, 145], "central canal": [323, 432],
                         "perforating canal": [278, 420], "trabeculae": [725, 311], "spongy bone": [650, 430]},
               "credit": "(a) compact bone with osteons, next to spongy bone (fig 6.12)"})
    b = panel({"fig": "6.13", "crop": [455, 205, 735, 592], "scale": 1.6, "margin": 92, "halo": True,
               "spots": {"lacuna": [630, 291], "osteocyte": [605, 358], "canaliculi": [656, 487],
                         "lamellae": [611, 493]},
               "blank": [[[452, 316], [479, 316], [479, 348], [463, 368], [452, 368]]],
               "credit": "(b) close-up: osteocytes in lacunae (fig 6.13)"})
    return stack([a, b], "Adapted from OpenStax Anatomy and Physiology 2e, figs 6.12 and 6.13, CC BY 4.0")


def calcium_loop():
    """ch6-ca-p1: blood calcium kept in range by PTH and calcitonin (OpenStax A&P 2e 6.7, fig 6.24)."""
    W, bw, gap = 412, 92, 14
    im, d = canvas(W, 300)
    xs = [4 + i * (bw + gap) for i in range(4)]
    # high calcium row
    y = 4
    d.text((4, y - 4 + 1), "WHEN BLOOD CALCIUM RISES", font=FONT, fill=EDGE["red"])
    y += 10
    hs = [box(d, xs[0], y, bw, "too high", "blood calcium above normal", "red"),
          box(d, xs[1], y, bw, "thyroid gland", "releases calcitonin", "purple"),
          box(d, xs[2], y, bw, "bone, kidneys", "osteoclasts slow down; kidneys keep less calcium", "cream"),
          box(d, xs[3], y, bw, "response", "blood calcium falls back to normal", "green")]
    for i in range(3):
        arrow(d, [(xs[i] + bw, y + 12), (xs[i + 1] - 1, y + 12)])
    top_end = y + max(hs)
    # normal band
    y = top_end + 8
    d.rectangle((4, y, W - 5, y + 14), fill=FILL["cream"], outline=INK)
    t = "NORMAL BLOOD CALCIUM: NEGATIVE FEEDBACK"
    d.text(((W - FONT.getlength(t)) // 2, y + 4 - 4 + 1), t, font=FONT, fill=INK)
    arrow(d, [(xs[3] + bw // 2, top_end), (xs[3] + bw // 2, y - 1)])
    band = y + 14
    # low calcium row
    y = band + 8
    d.text((4, y - 4 + 1), "WHEN BLOOD CALCIUM FALLS", font=FONT, fill=EDGE["blue"])
    y += 10
    h0 = box(d, xs[0], y, bw, "too low", "blood calcium below normal", "blue")
    h1 = box(d, xs[1], y, bw, "parathyroid", "parathyroid glands release PTH (parathyroid hormone)", "purple")
    yy = y
    targets = [("bone", "osteoclasts release calcium from bone"),
               ("kidneys", "keep more calcium; make calcitriol"),
               ("small intestine", "absorbs more calcium (calcitriol)")]
    mids = []
    for title, body in targets:
        h = box(d, xs[2], yy, bw, title, body, "cream")
        mids.append(yy + h // 2)
        yy += h + 4
    h3 = box(d, xs[3], y, bw, "response", "blood calcium rises back to normal", "green")
    arrow(d, [(xs[0] + bw, y + 12), (xs[1] - 1, y + 12)])
    jx = xs[1] + bw + gap // 2
    d.line((xs[1] + bw, y + 12, jx, y + 12), fill=INK)
    d.line((jx, mids[0], jx, mids[-1]), fill=INK)
    for m in mids:
        arrow(d, [(jx, m), (xs[2] - 1, m)])
    kx = xs[2] + bw + gap // 2
    for m in mids:
        d.line((xs[2] + bw, m, kx, m), fill=INK)
    d.line((kx, mids[0], kx, mids[-1]), fill=INK)
    arrow(d, [(kx, y + 12), (xs[3] - 1, y + 12)])
    arrow(d, [(xs[3] + bw // 2, y), (xs[3] + bw // 2, band + 1)])
    bottom = max(yy, y + h3) + 4
    im = im.crop((0, 0, W, bottom))
    return credit(im, d, "Based on OpenStax Anatomy and Physiology 2e, section 6.7 and fig 6.24")


def burns_and_nines():
    """ch5-dis-p1: how deep each burn degree reaches (layers from fig 5.2's own brackets) and the
    rule of nines on the front view of fig 1.12 (OpenStax A&P 2e 5.4)."""
    from PIL import ImageDraw
    spec = {"fig": "5.2", "crop": [140, 90, 790, 723], "scale": 1.0, "margin": 4, "spots": {},
            "credit": "(a) burn depth (fig 5.2)"}
    a = panel(spec)
    # room on the right for the depth brackets
    ext, d = canvas(a.width + 172, a.height + 30)
    ext.paste(a, (0, 0))
    k, ox, oy, m = 1 / F, 140, 90, 4
    Y = lambda y: int(4 + (y - oy) * k)
    x0 = int(m + (790 - ox) * k) + 6
    top = Y(176)                          # skin surface on the right face
    reach = [("1st degree", "epidermis only", Y(213)),
             ("2nd degree", "into the dermis", Y(330)),
             ("3rd degree", "full thickness of skin", Y(478)),
             ("4th degree", "into muscle and bone", Y(570) + 22)]
    for i, (name, note, bot) in enumerate(reach):
        x = x0 + i * 6
        d.line((x, top, x, bot), fill=INK)
        d.line((x - 2, top, x, top), fill=INK)
        d.line((x - 2, bot, x + 2, bot), fill=INK)
        tx = x0 + 30
        d.line((x, bot, tx - 2, bot), fill=INK)
        d.text((tx, bot - 9 - 4 + 1), name.upper(), font=FONT, fill=EDGE["red"])
        d.text((tx, bot - 2 - 4 + 1), note.upper(), font=FONT, fill=INK)
    a = ext
    b = panel({"fig": "1.12", "crop": [80, 20, 460, 860], "scale": 0.9, "margin": 84, "halo": True,
               "spots": {"head and neck 9%": [255, 90], "right arm 9%": [140, 330], "left arm 9%": [372, 330],
                         "front of trunk 18%": [258, 300], "perineum 1%": [262, 445],
                         "right leg 18%": [215, 640], "left leg 18%": [305, 640]},
               "credit": "(b) rule of nines (fig 1.12); back of trunk 18% more"})
    W = a.width + b.width + 8
    H = max(a.height, b.height)
    im, d = canvas(W, H)
    im.paste(a, (0, (H - a.height) // 2))
    im.paste(b, (a.width + 8, 0))
    return credit(im, d, "Adapted from OpenStax Anatomy and Physiology 2e, figs 5.2 and 1.12, CC BY 4.0")


BUILDERS = {"ch6-cell-p1": bone_wedge, "ch6-ca-p1": calcium_loop, "ch5-dis-p1": burns_and_nines}
