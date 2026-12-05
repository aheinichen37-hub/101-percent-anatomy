"""What's new pop-up (3.9.4): the newest changelog entry must match the footer version,
so a release without an entry is a deliberate choice, not a forgotten one, and versions run newest first."""
import pathlib, re

HTML = (pathlib.Path(__file__).resolve().parents[2] / "index.html").read_text(encoding="utf-8")


def _vers():
    block = HTML.split("const WHATS_NEW=[", 1)[1].split("\n];", 1)[0]
    return re.findall(r'\{v:"([\d.]+)"', block)


def test_newest_entry_matches_footer():
    footer = re.search(r'<div id="ver" aria-hidden="true">v([\d.]+)</div>', HTML).group(1)
    assert _vers() and _vers()[0] == footer, "add a WHATS_NEW entry for v%s (top of the list)" % footer


def test_entries_newest_first():
    key = lambda v: tuple(int(n) for n in v.split("."))
    vs = _vers()
    assert vs == sorted(vs, key=key, reverse=True)
