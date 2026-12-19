"""Histology ID cards and reading micrographs from real light micrographs (micro style 1.0.0). Version 1.0.0.

The histology cards (every id under "micro" in tools/pixel/batches.json) show a REAL light
micrograph, not pixel art. The photo is never pixelated, recoloured or retouched: it is only
cropped and scaled. Only the frame around it follows the pixel style:

  cream #fbf7ef border, a 3-px #241626 outline round the photo, everything on the 3-px grid;
  the marker is a ring (build_cards.HILITE, on the 3-px grid) round one clear example of the
  answer: one cell for a cell card, a representative patch for a tissue card;
  the answer image adds the 16-px Silkscreen name tag (build_cards.answer_art's plate and
  placement) with a leader to the ring; an 8-px Silkscreen credit line runs along the bottom.

For each card id:
  figs/id/<id>-q.jpg   the framed photo
  figs/id/<id>-m.png   the ring, same size, transparent elsewhere
  figs/id/<id>-a.jpg   framed photo + ring + name tag
and for each reading pair id (the micrograph half of a PIXEL + MICROGRAPH pair):
  figs/readings/<pid>-micro.jpg  one or more framed panels with pixel-font labels and leaders

Sources (all openly licensed, never NC/ND, never unlicensed):
  1. Berkshire Community College Bioscience Image Library (CC0), on Flickr, found through Openverse
     or the Flickr search page of its stream;
  2. Wikimedia Commons histology by known authors, CC BY or CC BY-SA (or PD/CC0).
Every pick, crop, ring and label is written by hand in tools/pixel/specs/micro.json after
looking at the photo; the originals are kept in tools/pixel/sources/micro/ (untrusted data: only
ever opened as images or parsed as JSON). Credits go to tools/pixel/credits/micro.json, the build
list to tools/pixel/reports/cards-micro.json (so the older picture builds skip these cards).

  python3 tools/pixel/build_micro.py search --q "adipose tissue" [--src flickr,commons,openverse]
  python3 tools/pixel/build_micro.py fetch                  # download every source in the spec
  python3 tools/pixel/build_micro.py cards [--ids a,b]      # build the cards
  python3 tools/pixel/build_micro.py readings [--ids p,q]   # build the reading micrographs
  python3 tools/pixel/build_micro.py sheet --ids a,b --out /tmp/sheet.png   # contact sheet
"""
import argparse
import html
import io
import json
import math
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)

SPEC = os.path.join(HERE, "specs", "micro.json")
SRC_DIR = os.path.join(HERE, "sources", "micro")
CREDITS = os.path.join(HERE, "credits", "micro.json")
REPORT = os.path.join(HERE, "reports", "cards-micro.json")
UA = "101anatomy-histology-builder/1.0 (educational study app; https://github.com/aheinichen37-hub)"

F = 3                                   # the frame, ring and text sit on a 3-px grid
OUTLINE = (0x24, 0x16, 0x26)
CREAM = (0xfb, 0xf7, 0xef)
HILITE = (0x4f, 0xd4, 0xff)             # = build_cards.HILITE
HILITE_DARK = (0x1f, 0x9f, 0xd0)        # = build_cards.HILITE_DARK
FONT16 = ImageFont.truetype(os.path.join(HERE, "Silkscreen-Regular.ttf"), 16)
FONT8 = ImageFont.truetype(os.path.join(HERE, "Silkscreen-Regular.ttf"), 8)
CREDIT_INK = (0x6d, 0x66, 0x70)
BORDER = 4                              # art px of cream round the photo (12 px)
FOOT = 9                                # art px of cream below it, for the credit line (27 px)
LICENSES_OK = {"cc0", "pdm", "pd", "by", "by-sa"}


# ---------- fetching (polite: User-Agent, waits out 429s) ---------------------------------

def get(url, tries=8, ua=UA):
    for _ in range(tries):
        req = urllib.request.Request(url, headers={"User-Agent": ua})
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                b = r.read()
            if b.startswith(b"You are making too many requests"):
                time.sleep(65)
                continue
            return b
        except urllib.error.HTTPError as e:
            if e.code in (429, 503):
                w = int((e.headers or {}).get("retry-after") or 60)
                print(f"  {e.code} from {urllib.parse.urlparse(url).netloc}, waiting {w + 5}s", file=sys.stderr)
                time.sleep(w + 5)
                continue
            raise
    raise RuntimeError("gave up on " + url)


def search_openverse(q):
    url = "https://api.openverse.org/v1/images/?" + urllib.parse.urlencode(
        {"q": q, "license": "cc0,pdm,by,by-sa", "page_size": 40})
    d = json.loads(get(url, tries=2))
    return [{"src": "openverse", "title": r["title"], "creator": r.get("creator"),
             "license": r["license"], "license_version": r.get("license_version"),
             "page": r.get("foreign_landing_url"), "url": r["url"], "thumb": r.get("thumbnail") or r["url"],
             "w": r.get("width"), "h": r.get("height")} for r in d.get("results", [])]


FLICKR_BCC = "146824358@N03"        # Berkshire Community College Bioscience Image Library
FLICKR_LIC = {9: "cc0", 10: "pdm", 4: "by", 5: "by-sa"}


def search_flickr(q, user=FLICKR_BCC):
    """The stream's own search page (the same photos Openverse indexes)."""
    url = "https://www.flickr.com/search/?" + urllib.parse.urlencode({"user_id": user, "view_all": 1, "text": q})
    s = get(url, ua="Mozilla/5.0 (X11; Linux x86_64) " + UA).decode("utf8", "replace")
    m = re.search(r"modelExport: (\{.*\}),\s*\n", s)
    if not m:
        return []
    data = json.loads(m.group(1))
    out = []

    def walk(o):
        if isinstance(o, dict):
            if o.get("_flickrModelRegistry") == "photo-lite-models" and "sizes" in o:
                sizes = {k: v["data"] for k, v in o["sizes"]["data"].items()}
                big = max(sizes.values(), key=lambda z: z["width"] * z["height"])
                lic = FLICKR_LIC.get(o.get("license"), "other:%s" % o.get("license"))
                out.append({"src": "flickr", "title": o.get("title"), "creator": o.get("realname") or o.get("username"),
                            "license": lic, "license_version": "1.0" if lic == "cc0" else "",
                            "page": "https://www.flickr.com/photos/%s/%s/" % (o.get("ownerNsid"), o.get("id")),
                            "url": "https:" + big["url"], "thumb": "https:" + sizes.get("n", sizes.get("m", big))["url"],
                            "w": big["width"], "h": big["height"], "desc": re.sub("<[^>]+>", "", o.get("description") or "")[:120]})
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(data)
    return out


def commons_info(titles):
    p = {"action": "query", "titles": "|".join(titles), "prop": "imageinfo",
         "iiprop": "url|size|extmetadata", "iiurlwidth": "320", "format": "json"}
    d = json.loads(get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(p)))
    out = []
    for pg in d.get("query", {}).get("pages", {}).values():
        if "imageinfo" not in pg:
            continue
        ii = pg["imageinfo"][0]
        em = {k: re.sub("<[^>]+>", "", html.unescape(str(v.get("value", "")))).strip() for k, v in ii.get("extmetadata", {}).items()}
        lic = em.get("LicenseShortName", "").lower()
        code = ("cc0" if "cc0" in lic else "by-sa" if "by-sa" in lic else "by" if re.search(r"cc[ -]by\b", lic)
                else "pd" if "public domain" in lic or lic.startswith("pd") else "other:" + lic)
        out.append({"src": "commons", "title": pg["title"], "creator": em.get("Artist", ""), "license": code,
                    "license_version": em.get("LicenseShortName", ""), "page": ii.get("descriptionurl"),
                    "url": ii["url"], "thumb": ii.get("thumburl", ii["url"]), "w": ii.get("width"), "h": ii.get("height"),
                    "desc": em.get("ImageDescription", "")[:160]})
    return out


def commons_cat(cat):
    """Files in a Commons category (category listing works when CirrusSearch is too busy)."""
    p = {"action": "query", "generator": "categorymembers", "gcmtitle": cat if cat.startswith("Category:") else "Category:" + cat,
         "gcmtype": "file", "gcmlimit": "60", "prop": "imageinfo", "iiprop": "url|size|extmetadata",
         "iiurlwidth": "320", "format": "json"}
    d = json.loads(get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(p)))
    return _commons_pages(d)


def _commons_pages(d):
    out = []
    for pg in d.get("query", {}).get("pages", {}).values():
        if "imageinfo" not in pg:
            continue
        ii = pg["imageinfo"][0]
        em = {k: re.sub("<[^>]+>", "", html.unescape(str(v.get("value", "")))).strip() for k, v in ii.get("extmetadata", {}).items()}
        lic = em.get("LicenseShortName", "").lower()
        code = ("cc0" if "cc0" in lic else "by-sa" if "by-sa" in lic else "by" if re.search(r"cc[ -]by\b", lic)
                else "pd" if "public domain" in lic or lic.startswith("pd") else "other:" + lic)
        out.append({"src": "commons", "title": pg["title"], "creator": em.get("Artist", ""), "license": code,
                    "license_version": em.get("LicenseShortName", ""), "page": ii.get("descriptionurl"),
                    "url": ii["url"], "thumb": ii.get("thumburl", ii["url"]), "w": ii.get("width"), "h": ii.get("height"),
                    "desc": em.get("ImageDescription", "")[:160]})
    return out


def commons_page(title):
    """One file's licence, author and original from its Commons page (the HTML page answers when the
    API is rate-limited). The licence is read from the page's machine-readable licence template."""
    t = title if title.startswith("File:") else "File:" + title
    url = "https://commons.wikimedia.org/wiki/" + urllib.parse.quote(t.replace(" ", "_"))
    s = get(url, ua="Mozilla/5.0 " + UA).decode("utf8", "replace")
    s = s.replace("&#95;", "_")
    lic = [html.unescape(x).strip() for x in re.findall(r'class="licensetpl_short"[^>]*>(.*?)<', s)]
    orig = re.search(r'href="(https://upload\.wikimedia\.org/wikipedia/commons/[0-9a-f]/[0-9a-f]{2}/[^"?]+)[^"]*utm_content=original', s) or \
        re.search(r'href="(https://upload\.wikimedia\.org/wikipedia/commons/[0-9a-f]/[0-9a-f]{2}/[^"?]+)', s)
    aut = re.search(r'>\s*Author\s*</td>\s*<td[^>]*>(.*?)</td>', s, re.S)
    desc = re.search(r'>\s*Description\s*</td>\s*<td[^>]*>(.*?)</td>', s, re.S)
    clean = lambda h: re.sub(r"\s+", " ", html.unescape(re.sub("<[^>]+>", " ", h or ""))).strip()
    code = "other"
    for L in lic:
        l = L.lower()
        if "cc0" in l: code = "cc0"
        elif "by-sa" in l: code = "by-sa"
        elif re.search(r"cc[ -]by\b", l) and "nc" not in l and "nd" not in l: code = "by"
        elif "public domain" in l or l.startswith("pd"): code = "pd"
        if code != "other":
            break
    return {"src": "commons", "title": t, "page": url, "licenses": lic, "license": code,
            "license_version": lic[0] if lic else "", "url": html.unescape(orig.group(1)) if orig else None,
            "creator": clean(aut.group(1)) if aut else "", "desc": clean(desc.group(1))[:300] if desc else ""}


def commons_cat_html(cat):
    """File titles in a Commons category, read from the category's HTML page."""
    c = cat if cat.startswith("Category:") else "Category:" + cat
    s = get("https://commons.wikimedia.org/wiki/" + urllib.parse.quote(c.replace(" ", "_")),
            ua="Mozilla/5.0 " + UA).decode("utf8", "replace")
    files = []
    for m in re.finditer(r'<a href="/wiki/(File:[^"]+)" class="galleryfilename', s):
        files.append(urllib.parse.unquote(html.unescape(m.group(1))).replace("_", " "))
    if not files:
        for m in re.finditer(r'href="/wiki/(File:[^"#?]+)"', s):
            f = urllib.parse.unquote(html.unescape(m.group(1))).replace("_", " ")
            if f not in files:
                files.append(f)
    thumbs = dict(re.findall(r'href="/wiki/(File:[^"]+)"[^>]*>\s*<img[^>]*src="([^"]+)"', s))
    out = []
    for f in files:
        k = urllib.parse.quote(f.replace(" ", "_"), safe=":()',!")
        th = next((v for kk, v in thumbs.items() if urllib.parse.unquote(kk).replace("_", " ") == f), None)
        out.append({"src": "commons", "title": f, "license": "?", "page": "https://commons.wikimedia.org/wiki/" + k,
                    "url": th, "thumb": th, "w": None, "h": None, "creator": ""})
    return out


def search_commons(q):
    p = {"action": "query", "list": "search", "srsearch": q, "srnamespace": "6", "srlimit": "40", "format": "json"}
    d = json.loads(get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(p)))
    titles = [r["title"] for r in d.get("query", {}).get("search", [])]
    out = []
    for i in range(0, len(titles), 20):
        out += commons_info(titles[i:i + 20])
    return out


def cmd_search(a):
    res = []
    for s in a.src.split(","):
        try:
            res += {"flickr": search_flickr, "commons": search_commons, "openverse": search_openverse,
                    "cat": commons_cat, "cathtml": commons_cat_html}[s](a.q)
        except Exception as e:                                  # noqa: BLE001
            print(f"[{s}] {e}", file=sys.stderr)
    res = [r for r in res if r["license"] in LICENSES_OK or a.all]
    os.makedirs(a.cache, exist_ok=True)
    tiles = []
    for i, r in enumerate(res[:a.n]):
        print(f"{i:2d} [{r['src']} {r['license']}] {r['w']}x{r['h']} {r['title']} | {r.get('creator', '')[:40]} | {r['page']}")
        try:
            im = Image.open(io.BytesIO(get(r["thumb"]))).convert("RGB")
            im.thumbnail((300, 220))
            tiles.append((i, im))
        except Exception as e:                                  # noqa: BLE001
            print("   thumb failed", e, file=sys.stderr)
    json.dump(res, open(os.path.join(a.cache, "last.json"), "w"), indent=1)
    if tiles:
        cols = 4
        rows = (len(tiles) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * 310, rows * 240), "white")
        d = ImageDraw.Draw(sheet)
        for k, (i, im) in enumerate(tiles):
            x, y = (k % cols) * 310, (k // cols) * 240
            sheet.paste(im, (x + 5, y + 16))
            d.text((x + 5, y + 2), str(i), fill="red")
        sheet.save(a.sheet)
        print("sheet:", a.sheet)


# ---------- the spec -----------------------------------------------------------------------

def load_spec():
    return json.load(open(SPEC))


def src_path(key):
    return os.path.join(SRC_DIR, key + ".jpg")


def cmd_fetch(a):
    spec = load_spec()
    os.makedirs(SRC_DIR, exist_ok=True)
    for key, s in spec["sources"].items():
        assert s["license"] in LICENSES_OK, (key, s["license"])
        p = src_path(key)
        if s.get("local"):                       # a file already in this repo (copied in by hand)
            continue
        if os.path.exists(p) and not a.force:
            continue
        b = get(s["download"], ua="Mozilla/5.0 (X11; Linux x86_64) " + UA)
        im = Image.open(io.BytesIO(b))           # parse as an image only
        im.convert("RGB").save(p, quality=95, subsampling=0) if im.format != "JPEG" else open(p, "wb").write(b)
        print("fetched", key, im.size)
        time.sleep(1)


def open_src(key):
    return Image.open(src_path(key)).convert("RGB")


# ---------- framing ------------------------------------------------------------------------

def credit_line(s):
    """Short credit for the bottom of the frame (full attribution is in credits/micro.json)."""
    lic = {"cc0": "CC0", "pdm": "PUBLIC DOMAIN", "pd": "PUBLIC DOMAIN", "by": "CC BY", "by-sa": "CC BY-SA"}[s["license"]]
    v = s.get("license_version", "")
    if s["license"] in ("by", "by-sa") and v:
        lic += " " + v
    return (s["short_creator"] + ", " + lic).upper()


def frame_size(canvas, foot=FOOT):
    W, H = canvas
    assert W % F == 0 and H % F == 0
    pw = W - 2 * (BORDER + 1) * F
    ph = H - (BORDER + foot + 2) * F
    return pw, ph


def crop_photo(src, crop, pw, ph):
    """Crop box [x0, y0, x1, y1] in source px, widened or heightened about its centre to the
    photo window's aspect (never squashed), then scaled with Lanczos. Returns the photo and
    the affine map source -> photo px."""
    x0, y0, x1, y1 = crop
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    w, h = x1 - x0, y1 - y0
    asp = pw / ph
    if w / h < asp:
        w = h * asp
    else:
        h = w / asp
    shrink = min(1.0, src.width / w, src.height / h)      # too big for the source: the largest that fits
    w, h = w * shrink, h * shrink
    x0, y0 = cx - w / 2, cy - h / 2
    x0 = min(max(0, x0), src.width - w)
    y0 = min(max(0, y0), src.height - h)
    box = (x0, y0, x0 + w, y0 + h)
    photo = src.resize((pw, ph), Image.LANCZOS, box=box)
    k = pw / w
    return photo, (k, x0, y0)


def to_photo(pt, T):
    k, x0, y0 = T
    return ((pt[0] - x0) * k, (pt[1] - y0) * k)


def framed(photo, canvas, credit):
    W, H = canvas
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    ox, oy = BORDER * F, BORDER * F
    pw, ph = photo.size
    d.rectangle((ox, oy, ox + pw + 2 * F - 1, oy + ph + 2 * F - 1), fill=OUTLINE)
    img.paste(photo, (ox + F, oy + F))
    if credit:
        art = Image.new("RGBA", (W // F, FOOT), (0, 0, 0, 0))
        ad = ImageDraw.Draw(art)
        ad.fontmode = "1"
        t = credit
        while FONT8.getlength(t) > W // F - 2 * BORDER and len(t) > 10:
            t = t[:-2]
        ad.text((BORDER, 2 - 4 + 1), t, font=FONT8, fill=CREDIT_INK)      # caps from y=2..7
        art = art.resize((W, FOOT * F), Image.NEAREST)
        img.paste(art, (0, oy + ph + 2 * F + 0), art)
    return img, (ox + F, oy + F)


def ring_mask(canvas, centre, radii, width=2):
    """Elliptical ring on the 3-px grid: art-px width `width` (6 px)."""
    W, H = canvas
    yy, xx = np.mgrid[0:H // F, 0:W // F].astype(np.float32) + 0.5
    cx, cy = centre[0] / F, centre[1] / F
    rx, ry = radii[0] / F, radii[1] / F
    r = np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2)
    scale = min(rx, ry)
    ring = (r <= 1 + width / scale / 2) & (r >= 1 - width / scale / 2)
    return ring


def up(a):
    return np.repeat(np.repeat(a, F, 0), F, 1)


# ---------- card build ---------------------------------------------------------------------

def card_names():
    out = os.path.join("/tmp", "_cards_micro.json")
    import subprocess
    subprocess.run([sys.executable, os.path.join(REPO, "tools/readings/dump_cards.py"),
                    os.path.join(REPO, "index.html"), out], check=True, capture_output=True)
    names = {}
    for u in json.load(open(out)):
        for d in u["decks"]:
            for it in d["items"]:
                names[it["id"]] = it["name"]
    return names


def place_ring(spec_ring, T, origin):
    cx, cy = to_photo(spec_ring["c"], T)
    k = T[0]
    r = spec_ring["r"]
    rx, ry = (r, r) if isinstance(r, (int, float)) else r
    return (cx + origin[0], cy + origin[1]), (rx * k, ry * k)


def name_tag(art_size, box, name, target, area=None):
    """build_cards.answer_art's plate on the art grid: placed clear of the ring's box, with a
    1-px leader to the ring and a 2x2 dot. Returns an RGBA art-grid overlay."""
    import build_cards as bc
    W, H = art_size
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    d.fontmode = "1"
    spot = None
    for font, line, top in ((bc.FONT, bc.LINE, bc.TOP), (bc.SMALL, 7, 4)):
        lines = bc.wrap(name, font, 150 if font is bc.FONT else 100)
        tw = int(max(font.getlength(l) for l in lines))
        th = line * len(lines) - 2
        pw, ph = tw + 8, th + 8
        ax, ay, aw, ah = area or (0, 0, W, H)      # keep the plate on the photo, off the frame
        b = (box[0] - ax, box[1] - ay, box[2] - ax, box[3] - ay)
        spot = bc.place_plate(aw, ah, b, pw, ph)
        if spot:
            spot = (spot[0] + ax, spot[1] + ay)
            break
    if spot is None:
        spot = (0, 0)
    bx, by = spot
    x, y = target(bx + pw / 2, by + ph / 2)
    ex = min(max(x, bx), bx + pw - 1)
    ey = min(max(y, by), by + ph - 1)
    d.line((ex, ey, x, y), fill=bc.INK + (255,), width=1)
    d.rectangle((x - 1, y - 1, x, y), fill=bc.INK + (255,))
    d.rectangle((bx, by, bx + pw - 1, by + ph - 1), fill=bc.PLATE + (255,), outline=bc.INK + (255,))
    for i, l in enumerate(lines):
        d.text((bx + 4, by + 4 + line * i - top), l, font=font, fill=bc.INK + (255,))
    return ov


def build_card(cid, c, spec, names, out):
    s = spec["sources"][c["src"]]
    canvas = tuple(c.get("canvas", spec["canvas"]))
    pw, ph = frame_size(canvas)
    photo, T = crop_photo(open_src(c["src"]), c["crop"], pw, ph)
    q, origin = framed(photo, canvas, credit_line(s))
    centre, radii = place_ring(c["ring"], T, origin)
    ring = ring_mask(canvas, centre, radii)
    W, H = canvas
    mo = np.zeros((H // F, W // F, 4), np.uint8)
    mo[ring] = HILITE + (255,)
    m = Image.fromarray(up(mo), "RGBA")
    frac = (np.asarray(m)[..., 3] > 20).mean()
    assert 0.001 < frac < 0.45, (cid, frac)
    # answer: ring (light with a dark inner edge, like a painted rim) + name tag
    a = q.copy()
    ra = np.asarray(a).copy()
    rr = up(ring)
    ra[rr] = HILITE
    inner = up(ring & ~ring_mask(canvas, centre, (radii[0] + F, radii[1] + F)))
    ra[inner] = HILITE_DARK
    a = Image.fromarray(ra)
    ys, xs = np.nonzero(ring)
    box = (int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max()))
    cxa, cya = centre[0] / F, centre[1] / F
    rxa, rya = radii[0] / F, radii[1] / F

    def target(px_, py_):            # the point on the ring facing the plate
        ang = math.atan2((py_ - cya) / rya, (px_ - cxa) / rxa)
        return int(round(cxa + (rxa + 1) * math.cos(ang))), int(round(cya + (rya + 1) * math.sin(ang)))
    area = (origin[0] // F + 1, origin[1] // F + 1, photo.width // F - 2, photo.height // F - 2)
    tag = name_tag((W // F, H // F), box, names.get(cid, cid), target, area).resize((W, H), Image.NEAREST)
    a.paste(tag, (0, 0), tag)
    q.save(os.path.join(out, f"{cid}-q.jpg"), quality=95, subsampling=0)
    m.save(os.path.join(out, f"{cid}-m.png"))
    a.save(os.path.join(out, f"{cid}-a.jpg"), quality=95, subsampling=0)
    return frac


def credit_entry(key, s, files):
    lic = {"cc0": "CC0 1.0", "pdm": "Public Domain Mark", "pd": "Public domain", "by": "CC BY", "by-sa": "CC BY-SA"}[s["license"]]
    if s["license"] in ("by", "by-sa") and s.get("license_version"):
        lic += " " + s["license_version"]
    attrib = f"\"{s['title']}\" by {s['creator']}, {lic}"
    if s["license"] in ("by", "by-sa"):
        attrib += f", via {s['via']}" if s.get("via") else ""
        attrib += "; cropped and framed" + (", shared under the same licence" if s["license"] == "by-sa" else "")
    return {"files": files, "source_key": key, "title": s["title"], "creator": s["creator"], "license": lic,
            "license_code": s["license"], "source_page": s["page"], "download": s["download"],
            "original_file": s.get("original", s["download"]), "attribution": attrib}


def cmd_cards(a):
    spec = load_spec()
    names = card_names()
    ids = a.ids.split(",") if a.ids else list(spec["cards"])
    out = a.out
    os.makedirs(out, exist_ok=True)
    official = os.path.abspath(out) == os.path.abspath(os.path.join(REPO, "figs/id"))
    report = json.load(open(REPORT)) if os.path.exists(REPORT) else {}
    credits = json.load(open(CREDITS)) if os.path.exists(CREDITS) else {}
    for cid in ids:
        c = spec["cards"][cid]
        frac = build_card(cid, c, spec, names, out)
        s = spec["sources"][c["src"]]
        if official:
            report[cid] = {"status": "ok", "kind": "micrograph", "style": "micro 1.0.0", "source": c["src"],
                           "license": s["license"]}
            credits[cid] = credit_entry(c["src"], s, [f"figs/id/{cid}-{x}" for x in ("q.jpg", "m.png", "a.jpg")])
        print(f"ok {cid} ({names.get(cid)}) ring {frac:.3%}")
    if official:
        os.makedirs(os.path.dirname(CREDITS), exist_ok=True)
        json.dump(report, open(REPORT, "w"), indent=1, sort_keys=True)
        json.dump(credits, open(CREDITS, "w"), indent=1, sort_keys=True)


# ---------- reading micrographs ------------------------------------------------------------

def label_panel(p, spec, width):
    """One framed panel with pixel-font labels in side margins and 1-px leaders to dots."""
    s = spec["sources"][p["src"]]
    canvas = tuple(p.get("canvas", (width, width * 3 // 4 // F * F)))
    pw, ph = frame_size(canvas, foot=BORDER)          # credits go once, under the whole sheet
    photo, T = crop_photo(open_src(p["src"]), p["crop"], pw, ph)
    img, origin = framed(photo, canvas, None)
    W, H = canvas
    art = Image.new("RGBA", (W // F, H // F), (0, 0, 0, 0))
    d = ImageDraw.Draw(art)
    d.fontmode = "1"
    for lb in p.get("labels", []):
        x, y = to_photo(lb["pt"], T)
        x, y = int((x + origin[0]) / F), int((y + origin[1]) / F)
        text = lb["text"].upper()
        tw = int(FONT8.getlength(text))
        bx = int((to_photo(lb["at"], T)[0] + origin[0]) / F)
        by = int((to_photo(lb["at"], T)[1] + origin[1]) / F)
        bx = min(max(1, bx - (tw + 5 if lb.get("side") == "l" else 0)), W // F - tw - 6)
        by = min(max(1, by - 5), H // F - 12)
        ex = bx + tw + 4 if x > bx + tw + 4 else (bx if x < bx else x)
        ey = by + 9 if y > by + 9 else (by if y < by else y)
        d.line((ex, ey, x, y), fill=OUTLINE + (255,), width=1)
        d.rectangle((x - 1, y - 1, x, y), fill=OUTLINE + (255,))
        d.rectangle((bx, by, bx + tw + 4, by + 9), fill=CREAM + (255,), outline=OUTLINE + (255,))
        d.text((bx + 3, by + 2 - 4 + 1), text, font=FONT8, fill=OUTLINE + (255,))
    ty = BORDER + 1
    for k, t in enumerate(x for x in (p.get("title"), p.get("sub")) if x):   # title plate, then a
        t = t.upper()                                                      # smaller "where" line
        tw = int(FONT8.getlength(t))
        fill, ink = (OUTLINE, CREAM) if k == 0 else (CREAM, OUTLINE)
        d.rectangle((BORDER + 1, ty, BORDER + tw + 6, ty + 9), fill=fill + (255,), outline=OUTLINE + (255,))
        d.text((BORDER + 4, ty + 2 - 4 + 1), t, font=FONT8, fill=ink + (255,))
        ty += 10
    art = art.resize((W, H), Image.NEAREST)
    img.paste(art, (0, 0), art)
    return img


def cmd_readings(a):
    spec = load_spec()
    ids = a.ids.split(",") if a.ids else list(spec["readings"])
    os.makedirs(a.out, exist_ok=True)
    credits = json.load(open(CREDITS)) if os.path.exists(CREDITS) else {}
    official = os.path.abspath(a.out) == os.path.abspath(os.path.join(REPO, "figs/readings"))
    for pid in ids:
        r = spec["readings"][pid]
        cols = r.get("cols", 1)
        width = r.get("panel_w", 720 if cols == 1 else 480)
        panels = [label_panel(p, spec, width) for p in r["panels"]]
        rows = (len(panels) + cols - 1) // cols
        W = sum(p.width for p in panels[:cols])
        H = sum(max(p.height for p in panels[i * cols:(i + 1) * cols]) for i in range(rows))
        keys = []
        for p in r["panels"]:
            if p["src"] not in keys:
                keys.append(p["src"])
        lines = []                                 # one credit per source, joined, wrapped
        for t in dict.fromkeys(credit_line(spec["sources"][k]) for k in keys):
            if lines and FONT8.getlength(lines[-1] + "; " + t) <= W // F - 2 * BORDER:
                lines[-1] += "; " + t
            else:
                lines.append(t)
        foot = (len(lines) * 7 + 4) * F
        sheet = Image.new("RGB", (W, H + foot), CREAM)
        art = Image.new("RGBA", (W // F, foot // F), (0, 0, 0, 0))
        ad = ImageDraw.Draw(art)
        ad.fontmode = "1"
        for i, t in enumerate(lines):
            ad.text((BORDER, 1 + 7 * i - 4 + 1), t, font=FONT8, fill=CREDIT_INK)
        art = art.resize((W, foot), Image.NEAREST)
        sheet.paste(art, (0, H), art)
        y = 0
        for i in range(rows):
            x = 0
            row = panels[i * cols:(i + 1) * cols]
            for p in row:
                sheet.paste(p, (x, y))
                x += p.width
            y += max(p.height for p in row)
        path = os.path.join(a.out, f"{pid}-micro.jpg")
        sheet.save(path, quality=92, subsampling=0)
        if official:
            credits[pid + "-micro"] = [credit_entry(k, spec["sources"][k], [f"figs/readings/{pid}-micro.jpg"]) for k in keys]
        print("ok", pid, sheet.size)
    if official:
        json.dump(credits, open(CREDITS, "w"), indent=1, sort_keys=True)


def cmd_sheet(a):
    ids = a.ids.split(",")
    tiles = []
    for cid in ids:
        q = Image.open(os.path.join(a.dir, f"{cid}-q.jpg")).convert("RGBA")
        m = Image.open(os.path.join(a.dir, f"{cid}-m.png")).convert("RGBA")
        qm = Image.alpha_composite(q, m).convert("RGB")
        an = Image.open(os.path.join(a.dir, f"{cid}-a.jpg")).convert("RGB")
        pair = Image.new("RGB", (q.width + an.width + 10, max(q.height, an.height) + 18), "white")
        pair.paste(qm, (0, 18))
        pair.paste(an, (q.width + 10, 18))
        ImageDraw.Draw(pair).text((4, 2), cid, fill="black")
        pair.thumbnail((a.w, a.w))
        tiles.append(pair)
    H = sum(t.height for t in tiles) + 4 * len(tiles)
    sheet = Image.new("RGB", (max(t.width for t in tiles), H), (200, 200, 200))
    y = 0
    for t in tiles:
        sheet.paste(t, (0, y))
        y += t.height + 4
    sheet.save(a.out)
    print(a.out, sheet.size)


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search")
    s.add_argument("--q", required=True)
    s.add_argument("--src", default="flickr,commons")
    s.add_argument("--n", type=int, default=24)
    s.add_argument("--all", action="store_true", help="list other licences too (never used)")
    s.add_argument("--cache", default="/tmp/micro-search")
    s.add_argument("--sheet", default="/tmp/micro-search/sheet.png")
    f = sub.add_parser("fetch")
    f.add_argument("--force", action="store_true")
    c = sub.add_parser("cards")
    c.add_argument("--ids")
    c.add_argument("--out", default=os.path.join(REPO, "figs/id"))
    r = sub.add_parser("readings")
    r.add_argument("--ids")
    r.add_argument("--out", default=os.path.join(REPO, "figs/readings"))
    sh = sub.add_parser("sheet")
    sh.add_argument("--ids", required=True)
    sh.add_argument("--dir", default=os.path.join(REPO, "figs/id"))
    sh.add_argument("--w", type=int, default=900)
    sh.add_argument("--out", required=True)
    a = ap.parse_args()
    {"search": cmd_search, "fetch": cmd_fetch, "cards": cmd_cards, "readings": cmd_readings, "sheet": cmd_sheet}[a.cmd](a)


if __name__ == "__main__":
    main()
