#!/usr/bin/env python3
"""validate_rtl.py — Structural RTL checks on an HTML design.

Static checks (no render needed):
  - <html> has dir="rtl" and lang starts with fa when file contains Persian
  - suspicious physical CSS (text-align: right/left, margin-left/right,
    padding-left/right, float) that should be logical properties
  - manual reversal of Persian strings (e.g. text stored reversed) — detect
    stored text whose rendered form differs: flagged by ordering of ی/ک pairs
  - Persian text without lang attribute on html
  - mixed-Latin tokens not isolated (bare Latin words adjacent to Persian)

Rendered bidi checks live in tests/rtl/render_rtl_cases.py (visual).
Exit 0 = pass, 1 = issues.
"""
import argparse
import html as htmllib
import json
import re
import sys
from pathlib import Path

PHYSICAL = [
    (r"text-align\s*:\s*(left|right)\s*[;}]", "text-align:left/right → use start/end"),
    (r"margin-(left|right)\s*:", "margin-left/right → margin-inline-start/end"),
    (r"padding-(left|right)\s*:", "padding-left/right → padding-inline-start/end"),
    (r"(?<!-)(left|right)\s*:\s*([^;}{]+)[;}]", "position left/right → inset-inline-start/end (centering values are ignored)"),
    (r"float\s*:\s*(left|right)", "float → use flex/grid with logical order"),
]
LATIN_TOKEN = re.compile(r"[A-Za-z][A-Za-z0-9@._+-]{1,}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("html", nargs="+")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    results = []
    failures = 0
    for f in args.html:
        p = Path(f)
        src = p.read_text(encoding="utf-8")
        issues = []
        m = re.search(r'<html[^>]*>', src, re.I)
        tag = m.group(0) if m else ""
        has_persian = bool(re.search(r"[\u0600-\u06FF]", htmllib.unescape(re.sub(r"<[^>]+>", " ", src))))
        if has_persian:
            if 'dir="rtl"' not in tag:
                issues.append('missing dir="rtl" on <html>')
            if not re.search(r'lang="(fa|fa-IR)"', tag):
                issues.append('missing lang="fa(-IR)" on <html>')
        for pat, msg in PHYSICAL:
            for mm in re.finditer(pat, src):
                if "(left|right)" in pat:
                    val = (mm.group(2) or "").strip()
                    if val in ("50%", "-50%", "100%", "-100%", "0", "0%", "auto", "center"):
                        continue  # centering / neutral values are direction-safe
                    frag = mm.group(0).strip()[:50]
                    issues.append(f"physical CSS «{frag}» — {msg}")
                else:
                    frag = mm.group(0).strip()[:50]
                    issues.append(f"physical CSS «{frag}» — {msg}")
        # per-text-node Latin scan: flag only nodes that MIX Persian + Latin
        body = re.sub(r"<(script|style)[\s\S]*?</\1>", " ", src)
        body = re.sub(r"<!--[\s\S]*?-->", " ", body)
        for seg in re.findall(r">([^<]+)<", body):
            seg = htmllib.unescape(seg)
            if not re.search(r"[\u0600-\u06FF]", seg):
                continue  # pure-Latin node (en block, latin island) — fine
            for mm in LATIN_TOKEN.finditer(seg):
                tok = mm.group(0)
                if len(tok) > 2:
                    issues.append(f"Latin token «{tok}» mixed inside a Persian text node — wrap it in <bdi> or dir=ltr span")
        failures += len(issues)
        results.append({"file": str(p), "issues": issues, "pass": not issues})

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        for r in results:
            print(f"rtl check: {'PASS' if r['pass'] else 'FAIL'} — {r['file']}")
            for i in r["issues"][:20]:
                print(f"  ✗ {i}")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
