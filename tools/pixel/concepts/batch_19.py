"""Batch 19 reading pictures: implantation, pregnancy, labor and a Punnett square. Anatomy is cut
from OpenStax A&P 2e figures (keep.json hand fixes); the flows and the square are drawn here.
Facts follow OpenStax A&P 2e chapter 28."""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_concept import canvas, box, FONT, INK, GREY, EDGE, FILL, arrow, px
from batch_11 import soft, text, point, finish, CC, BASED
from batch_14 import paste, labels


def implantation():
    im, d = canvas(440, 560)
    text(d, (220, 4), "the first week, from ovulation to implantation", INK, 420, True)
    to = paste(im, "27.14", [420, 122, 860, 492], 250, (95, 16))

    def marker(x, y, n):
        d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=FILL["green"], outline=INK)
        text(d, (x, y - 3), n, INK, 12, True)

    for n, spot in (("1", (500, 182)), ("2", (562, 172)), ("3", (610, 190)), ("4", (662, 232)), ("5", (697, 208))):
        marker(*to(*spot), n)
    text(d, (4, 110), "ovulation: the ovary releases the egg", INK, 84)
    point(d, (80, 128), to(515, 245))
    text(d, (356, 40), "uterine tube", INK, 80)
    point(d, (354, 44), to(590, 182))
    text(d, (356, 110), "endometrium (uterine lining)", INK, 80)
    point(d, (354, 114), to(682, 252))
    y = 246

    def stage(x, y, w, fig, crop, width, title, sub):
        art = soft(fig, crop, width)
        im.paste(art, (x + (w - width) // 2, y))
        text(d, (x + w // 2, y + art.height + 4), title, INK, w, True)
        if sub:
            text(d, (x + w // 2, y + art.height + 20), sub, GREY, w, True)

    stage(4, y, 140, "28.2", [200, 36, 456, 272], 90, "1. fertilization", "in the uterine tube; makes the zygote")
    stage(150, y, 140, "28.4", [31, 30, 217, 216], 72, "2. cleavage", "the zygote divides: 2, 4, 8 cells")
    stage(296, y, 140, "28.4", [31, 289, 222, 512], 68, "3. morula", "a solid ball of about 16 cells")
    y = 392
    art = soft("28.4", [493, 289, 682, 512], 90)
    im.paste(art, (100, y))
    k = 90 / 189
    at = lambda a, b: (100 + round((a - 493) * k), y + round((b - 289) * k))
    text(d, (4, y + 16), "trophoblast", INK, 80)
    point(d, (78, y + 20), at(512, 380))
    text(d, (4, y + 76), "inner cell mass", INK, 80)
    point(d, (76, y + 80), at(585, 428))
    text(d, (146, y + art.height + 4), "4. blastocyst", INK, 140, True)
    stage(270, y, 150, "28.6", [18, 462, 328, 788], 100, "5. implantation", "the blastocyst burrows into the endometrium")
    return finish(im, d, 536, CC + "figs 27.14, 28.2, 28.4 and 28.6, CC BY 4.0")


def pregnancy():
    im, d = canvas(440, 500)
    to = paste(im, "28.11", [18, 94, 374, 450], 250, (95, 4))
    labels(d, to, "left", 4, [("amniotic fluid", 40, (112, 222)), ("yolk sac", 84, (178, 170)), ("fetus", 130, (150, 270)),
                              ("amnion", 210, (182, 368))], 80)
    labels(d, to, "right", 356, [("placenta", 40, (232, 139)), ("umbilical cord", 160, (232, 288)),
                                 ("chorion", 200, (250, 319))], 80)
    text(d, (220, 260), "the placenta, enlarged", EDGE["purple"], 200, True)
    to = paste(im, "28.11", [508, 104, 862, 442], 200, (120, 274))
    labels(d, to, "left", 4, [("amniotic fluid", 310, (535, 210)), ("amnion", 370, (609, 250)),
                              ("umbilical cord vessels", 430, (545, 420))], 90)
    labels(d, to, "right", 346, [("chorion", 290, (617, 366)), ("chorionic villi", 340, (652, 228)),
                                 ("placenta", 420, (778, 420))], 90)
    return finish(im, d, 470, CC + "fig 28.11, CC BY 4.0")


def labor():
    im, d = canvas(440, 270)
    for x, (crop, fig, title, sub) in zip((4, 150, 296), (
            ([515, 36, 722, 376], "28.21", "1. dilation", "contractions open the cervix to about 10 cm"),
            ([101, 476, 331, 670], "28.21", "2. birth", "the baby moves through the birth canal"),
            ([104, 988, 338, 1196], "28.21", "3. afterbirth", "the placenta is delivered"))):
        w = 140
        width = 104 if x == 4 else 140
        art = soft(fig, crop, width)
        im.paste(art, (x + (w - width) // 2, 8 + (172 - art.height) // 2))
        text(d, (x + w // 2, 190), title, EDGE["red"], w, True)
        text(d, (x + w // 2, 206), sub, INK, w - 10, True)
    for x in (141, 287):
        arrow(d, [(x, 94), (x + 12, 94)])
    return finish(im, d, 240, CC + "fig 28.21, CC BY 4.0")


def punnett():
    im, d = canvas(384, 300)
    text(d, (192, 6), "two carriers cross", INK, 300, True)
    x0, y0, s = 112, 56, 74
    text(d, (x0 + s, 22), "one parent's alleles", GREY, 200, True)
    text(d, (10, y0 + s - 10), "other parent's alleles", GREY, 70)

    def big(x, y, t, colour=INK):     # the pixel font is all caps, so case is drawn as size
        from PIL import ImageFont
        from build_concept import HERE
        f = ImageFont.truetype(os.path.join(HERE, "Silkscreen-Regular.ttf"), 16)
        d.text((x - f.getlength(t) // 2, y - 10), t, font=f, fill=colour)

    def pair(cx, cy, g):
        # capital = dominant allele, small box letter = recessive
        for i, a in enumerate(g):
            x = cx - 12 + 24 * i
            if a == "A":
                big(x, cy, "A")
            else:
                _small_a(d, x, cy)

    for i, a in enumerate("Aa"):
        (big(x0 + s // 2 + s * i, y0 - 12, "A") if a == "A" else _small_a(d, x0 + s // 2 + s * i, y0 - 12))
        (big(x0 - 14, y0 + s // 2 + s * i, "A") if a == "A" else _small_a(d, x0 - 14, y0 + s // 2 + s * i))
    cells = (("AA", "Aa"), ("Aa", "aa"))
    for r in range(2):
        for c in range(2):
            g = cells[r][c]
            fill = FILL["red"] if g == "aa" else FILL["blue"]
            d.rectangle((x0 + s * c, y0 + s * r, x0 + s * c + s, y0 + s * r + s), fill=fill, outline=INK)
            pair(x0 + s * c + s // 2, y0 + s * r + s // 2, g)
    for x, n, g in ((70, "1", "AA"), (164, "2", "Aa"), (258, "1", "aa")):
        big(x, 218, n + " x")
        pair(x + 40, 218, g)
    text(d, (192, 232), "3 show the dominant trait : 1 shows the recessive trait", EDGE["blue"], 370, True)
    text(d, (192, 250), "children with one of each allele are carriers", GREY, 300, True)
    return finish(im, d, 262, BASED + "ch. 28, CC BY 4.0")


def _small_a(d, x, y):
    """A lowercase a, drawn on the pixel grid (the Silkscreen font has capitals only)."""
    rows = (".XXXXX..", "......X.", "......XX", ".XXXXXXX", "XX....XX", "XX...XXX", ".XXXX.XX")
    for j, row in enumerate(rows):
        for i, c in enumerate(row):
            if c == "X":
                d.point((x - 4 + i, y - 2 + j), fill=INK)


BUILDERS = {"ch28-emb-p1": implantation, "ch28-preg-p1": pregnancy, "ch28-birth-p1": labor, "ch28-gen-p1": punnett}
