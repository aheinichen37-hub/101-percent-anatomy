"""Content rework builder (v1.1.0).

Reads every tools/rework/units/chN.py and writes the /*EX*/ block of index.html:
  extras   "deck|Answer" or "@card-id" -> {v, ex, acc, close, conf}
  special  Application (Clinic/Gym) and Put-in-order decks; "term" decks are new regular decks
           (built with D() at load, they join the mastery-check pool but never re-lock its gate)
Each unit file may define NEW = {deck: [deck lines]} for cards appended at a deck's end (IDs stay
locked), APP, ORD (scenario and order cards) and TERM = [{id, name, q, lines}] for new decks.
Run: python3 tools/rework/build.py   (idempotent), then python3 tools/card_ids.py --update
"""
import importlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
INDEX = os.path.join(HERE, "..", "..", "index.html")
sys.path.insert(0, os.path.join(HERE, "units"))
import _kit

def unit_files():
    return sorted((f[:-3] for f in os.listdir(os.path.join(HERE, "units")) if re.fullmatch(r"ch\d+\.py", f)),
                  key=lambda n: int(n[2:]))

def main():
    s = open(INDEX, encoding="utf-8").read()
    special, new_count = [], 0
    for name in unit_files():
        m = importlib.import_module(name)
        for deck, lines in getattr(m, "NEW", {}).items():
            mm = re.search(r'D\("' + re.escape(deck) + r'",[^`]*`\n(.*?)\n`\)', s, re.S)
            body = mm.group(1)
            have = {ln.split("|")[0].strip().lstrip("~") for ln in body.split("\n")}
            add = [ln for ln in lines if ln.split("|")[0].strip() not in have]
            if add:
                s = s[:mm.end(1)] + "\n" + "\n".join(add) + s[mm.end(1):]
                new_count += len(add)
        for t in getattr(m, "TERM", []):
            special.append({"id": t["id"], "unit": name, "name": t["name"], "q": t["q"], "kind": "term",
                            "text": "\n".join(t["lines"])})
        if getattr(m, "APP", None):
            special.append({"id": name + "-app", "unit": name, "name": "Application: Clinic & Gym", "q": "Pick the best answer.",
                            "kind": "app", "cards": m.APP})
        if getattr(m, "ORD", None):
            special.append({"id": name + "-ord", "unit": name, "name": "Put It in Order", "q": "Tap in order.",
                            "kind": "order", "cards": m.ORD})
    block = "/*EX*/" + json.dumps({"extras": _kit.X, "special": special}, ensure_ascii=False, separators=(",", ":")) + "/*END EX*/"
    s, n = re.subn(r"/\*EX\*/.*?/\*END EX\*/", lambda _: block, s, flags=re.S)
    if n != 1:
        raise SystemExit("extras marker not found")
    open(INDEX, "w", encoding="utf-8").write(s)
    print(f"units: {', '.join(unit_files())} | extras: {len(_kit.X)} cards | special decks: {len(special)} | new cards this run: {new_count}")

if __name__ == "__main__":
    main()
