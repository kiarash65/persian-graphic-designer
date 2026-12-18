#!/usr/bin/env python3
"""poster_qa.py — verify every gallery poster: files present, rendered PNG
dimensions, design-check PASS recorded in qa-report.json, sample-note label."""
import json
import sys
from pathlib import Path

from PIL import Image

ROOT = Path("/home/z/my-project/persian-graphic-designer")
GAL = ROOT / "examples/gallery"


def main() -> int:
    fails = []
    n = 0
    for d in sorted(GAL.iterdir()):
        if not d.is_dir() or not d.name.startswith("poster-"):
            continue
        n += 1
        png = d / "poster.png"
        small = d / "poster-small.png"
        html = d / "design.html"
        qa = d / "qa-report.json"
        brief = d / "brief.md"
        for f in (png, small, html, qa, brief):
            if not f.exists():
                fails.append(f"{d.name}: missing {f.name}")
        if png.exists():
            im = Image.open(png)
            if im.size != (2160, 2700):
                fails.append(f"{d.name}: png {im.size} != 2160x2700")
        if qa.exists():
            rep = json.loads(qa.read_text())
            if not rep.get("pass"):
                fails.append(f"{d.name}: design-check not PASS")
        if html.exists() and "نمونه" not in html.read_text(encoding="utf-8"):
            fails.append(f"{d.name}: sample-content label missing")
    print(f"poster_qa: {n - len(fails)}/{n} pass")
    for f in fails:
        print("  -", f)
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
