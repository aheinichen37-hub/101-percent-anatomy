"""dump_cards 1.1.0: load the app in a headless browser and write every deck's cards (incl. the STRUCT/MITO-built u1- decks) to JSON.
Usage: python3 dump_cards.py path/to/index.html out.json"""
import json, sys, pathlib
from playwright.sync_api import sync_playwright
app = pathlib.Path(sys.argv[1]).resolve()
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    pg.goto(app.as_uri()); pg.wait_for_timeout(1200)
    data = pg.evaluate("""() => UNITS.map(u => ({id:u.id, name:u.name, decks:u.decks.map(id => {
        const d = DECKS[id]; return {id, name:d.name, kind:d.kind||"", items:(d.items||[]).map(c => ({
          id:c.id, name:c.name, accept:c.accept||[], clue:c.clue||"", v:c.v||[], ex:c.ex||""}))};})}))""")
    legacy = pg.evaluate("""() => ({struct: STRUCT.map(c => ({id:"s-"+c.id, name:c.name, accept:c.accept||[], clue:c.fn||"", v:[], ex:""})),
        mito: MITO.map(c => ({id:"m-"+c.id, name:c.name, accept:c.accept||[], clue:c.fn||"", v:[], ex:""}))})""")
    for u in data:
        for d in u["decks"]:
            if d["id"] in ("u1-org", "u1-fn"): d["items"] = legacy["struct"]
            if d["id"] == "u1-mit": d["items"] = legacy["mito"]
    b.close()
json.dump(data, open(sys.argv[2], "w"), indent=1)
n = sum(len(d["items"]) for u in data for d in u["decks"])
print(f"{len(data)} units, {sum(len(u['decks']) for u in data)} decks, {n} cards")
