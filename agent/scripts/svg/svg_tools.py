#!/usr/bin/env python3
"""svg_tools.py — SVG utilities shared by agent skills: sanitize (strip scripts/
event handlers/external refs), validate (well-formed + dimensions), optimize
(strip metadata/comments, round coordinates). Single entry point:

  python3 svg_tools.py sanitize in.svg out.svg
  python3 svg_tools.py validate in.svg            # prints JSON report, exit 1 on problems
  python3 svg_tools.py optimize in.svg out.svg [--precision 1]
"""
import argparse
import json
import math
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

SVG_NS = "http://www.w3.org/2000/svg"


def sanitize(src: str) -> str:
    # strip scripts, event handlers, foreignObject, external references
    src = re.sub(r"<script[\s\S]*?</script>", "", src, flags=re.I)
    src = re.sub(r"<foreignObject[\s\S]*?</foreignObject>", "", src, flags=re.I)
    src = re.sub(r'\son\w+="[^"]*"', "", src, flags=re.I)
    src = re.sub(r"\son\w+='[^']*'", "", src, flags=re.I)
    src = re.sub(r'href="(?!#)(?!data:)[^"]*"', 'href="#"', src)
    return src


def validate(src: str) -> dict:
    report = {"well_formed": False, "root": None, "width": None, "height": None,
              "elements": 0, "texts": 0, "problems": []}
    try:
        root = ET.fromstring(src)
        report["well_formed"] = True
        report["root"] = root.tag.rsplit("}", 1)[-1]
        report["width"], report["height"] = root.get("width"), root.get("height")
        report["elements"] = sum(1 for _ in root.iter())
        report["texts"] = sum(1 for e in root.iter()
                              if e.tag.rsplit("}", 1)[-1] in ("text", "tspan"))
        if report["root"] != "svg":
            report["problems"].append(f"root element is <{report['root']}>, expected <svg>")
        if "<script" in src:
            report["problems"].append("contains <script> — run sanitize")
        if re.search(r'\son\w+="', src):
            report["problems"].append("contains event handler attributes — run sanitize")
        if "foreignObject" in src:
            report["problems"].append("contains foreignObject")
    except ET.ParseError as e:
        report["problems"].append(f"not well-formed XML: {e}")
    return report


def optimize(src: str, precision: int = 1) -> str:
    src = sanitize(src)
    src = re.sub(r"<!--[\s\S]*?-->", "", src)
    src = re.sub(r"<metadata[\s\S]*?</metadata>", "", src, flags=re.I)

    def rnd(m):
        v = float(m.group(0))
        return f"{v:.{precision}f}".rstrip("0").rstrip(".")

    src = re.sub(r"-?\d+\.\d{3,}", rnd, src)
    src = re.sub(r"\s{2,}", " ", src)
    return src


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("action", choices=["sanitize", "validate", "optimize"])
    ap.add_argument("input")
    ap.add_argument("output", nargs="?")
    ap.add_argument("--precision", type=int, default=1)
    a = ap.parse_args()
    src = Path(a.input).read_text(encoding="utf-8")
    if a.action == "sanitize":
        Path(a.output).write_text(sanitize(src), encoding="utf-8")
        print(f"sanitized → {a.output}")
    elif a.action == "optimize":
        out = optimize(src, a.precision)
        Path(a.output).write_text(out, encoding="utf-8")
        print(f"optimized → {a.output} ({len(src)} → {len(out)} bytes)")
    else:
        rep = validate(src)
        print(json.dumps(rep, ensure_ascii=False, indent=2))
        return 0 if not rep["problems"] else 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
