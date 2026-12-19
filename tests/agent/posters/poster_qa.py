#!/usr/bin/env python3
"""poster_qa.py — verify every gallery poster (files present, rendered PNG
dimensions, design-check PASS recorded in qa-report.json, sample-note label)
AND every agent-generated example (brief + 2160x2700 screenshot + design.html
that passes a LIVE design check at QA time)."""
import json
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
GAL = ROOT / "examples/gallery"
AG = ROOT / "examples/agent-generated"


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
    # ---- phase 2: agent-generated examples — live design check ----
    import subprocess
    ag_n = 0
    for d in sorted(AG.iterdir()):
        if not d.is_dir():
            continue
        html = d / "design.html"
        if not html.exists():
            continue
        ag_n += 1
        for f in (d / "brief.md", d / "screenshot.png"):
            if not f.exists():
                fails.append(f"{d.name}: missing {f.name}")
        if html.exists() and "نمونه" not in html.read_text(encoding="utf-8"):
            fails.append(f"{d.name}: sample-content label missing")
        if html.exists():
            r = subprocess.run(
                [sys.executable, str(ROOT / "agent/scripts/validate/check_design.py"),
                 str(html)], capture_output=True, text=True)
            if r.returncode != 0 or "PASS" not in r.stdout:
                fails.append(f"{d.name}: live design check FAIL — "
                             + (r.stdout.strip().splitlines()[1] if len(r.stdout.strip().splitlines()) > 1 else r.stdout[:120]))
    print(f"agent-generated examples: {ag_n}")
    total = n + ag_n
    print(f"poster_qa: {total - len(fails)}/{total} pass")
    for f in fails:
        print("  -", f)
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
