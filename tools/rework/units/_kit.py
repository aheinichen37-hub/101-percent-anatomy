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
