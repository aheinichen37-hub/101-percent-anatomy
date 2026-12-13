"""Shared helper for unit content files. x(deck, answer, ...) adds extras for the first card with that
answer; x("@<card id>", ...) targets one card by id (for decks that repeat an answer)."""
X = {}
def x(deck, ans=None, v=(), ex=None, acc=(), close=None, conf=None):
    e = {}
    if v: e["v"] = list(v)
    if ex: e["ex"] = ex
    if acc: e["acc"] = list(acc)
    if close: e["close"] = close
    if conf: e["conf"] = conf
    X[deck if deck.startswith("@") else deck + "|" + ans] = e


def E(deck, text):
    """Compact form, one card per line:
         Answer || extra wording // another wording || why || conf: typed=message; typed=message || close: typed=message
       Fields after 'why' are optional and may come in either order. Answer '@N' targets card deck-N
       (for decks that repeat an answer)."""
    for ln in text.strip().split("\n"):
        ln = ln.strip()
        if not ln or ln.startswith("#"):
            continue
        p = [f.strip() for f in ln.split("||")]
        ans, v = p[0], [w.strip() for w in (p[1] if len(p) > 1 else "").split("//") if w.strip()]
        ex = p[2] if len(p) > 2 and p[2] else None
        conf, close = {}, {}
        for f in p[3:]:
            kind, _, body = f.partition(":")
            tgt = conf if kind.strip() == "conf" else close
            for pair in body.split(";"):
                if "=" in pair:
                    k, _, msg = pair.partition("=")
                    tgt[k.strip()] = msg.strip()
        if ans.startswith("@"):
            x("@" + deck + "-" + ans[1:], v=v, ex=ex, conf=conf or None, close=close or None)
        else:
            x(deck, ans, v=v, ex=ex, conf=conf or None, close=close or None)
