#!/usr/bin/env python3
"""Make teeter/v2/index.html from teeter/index.html.

v2 is the landing page reworked with the apple-design skill. It is derived, not
copied by hand, so every figure and number on it is the current page's (which
come from the published campaign record, see tools/build_teeter_site.py). Run
this after that script. `--check` compares instead of writing.

The current page, ../css and ../js are not touched; v2 loads them from one
level up, plus its own v2.css, site.js and machine.js.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "teeter" / "index.html"
OUT = ROOT / "teeter" / "v2" / "index.html"

SWAPS = [
    ('href="css/fonts.css"', 'href="../css/fonts.css"'),
    ('<link rel="stylesheet" href="css/site.css">', '<link rel="stylesheet" href="../css/site.css">\n<link rel="stylesheet" href="v2.css">'),
    ('src="vendor/', 'src="../vendor/'),
    ('src="js/machine.js"', 'src="machine.js"'),
    ('src="js/site.js"', 'src="site.js"'),
    ('href="brand/', 'href="../brand/'),
    ('href="app/"', 'href="../app/"'),
    ('content="assets/og.png"', 'content="../assets/og.png"'),
    ('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex">'),
]


def build():
    html = SRC.read_text()
    for old, new in SWAPS:
        if html.count(old) < 1:
            sys.exit(f"build_teeter_v2: {old!r} not found in {SRC.name}; the page changed, update SWAPS")
        html = html.replace(old, new)
    return html


if __name__ == "__main__":
    html = build()
    if "--check" in sys.argv:
        ok = OUT.exists() and OUT.read_text() == html
        print("teeter/v2/index.html:", "current" if ok else "STALE, run tools/build_teeter_v2.py")
        sys.exit(0 if ok else 1)
    OUT.write_text(html)
    print("wrote", OUT.relative_to(ROOT))
