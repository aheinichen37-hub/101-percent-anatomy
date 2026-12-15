"""Which cards are pixel art: the union of tools/pixel/reports/cards-*.json. Version 1.0.0.

One report file per batch, so batches built in parallel never edit the same file.
"""
import glob
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def pixel_cards():
    out = {}
    for f in sorted(glob.glob(os.path.join(HERE, "reports", "cards-*.json"))):
        try:
            out.update(json.load(open(f)))
        except (OSError, ValueError):
            pass
    return out
