#!/usr/bin/env python3
"""build_fonts_json.py — Build resources/metadata/fonts.json for the Manual
Studio (and the agent's font panel): families with weights, css files and
categories. Shared, non-AI resource."""
import json
import sys
from pathlib import Path

import yaml

ROOT = Path("/home/z/my-project/persian-graphic-designer")
CAT = ROOT / "resources/fonts/catalog/fonts.yaml"
OUT = ROOT / "resources/metadata/fonts.json"

catalog = yaml.safe_load(open(CAT))
fams = []
for e in catalog:
    if not (e.get("bundled") and e.get("downloaded")):
        continue
    files = []
    for f in e.get("files", []):
        files.append({
            "file": f["file"],
            "url": "/resources/fonts/open/" + f["file"],
            "weight": f.get("weight_class") or 400,
            "italic": bool(f.get("is_italic")),
            "axes": [a["tag"] for a in (f.get("axes") or [])],
        })
    if not files:
        continue
    fams.append({
        "id": e["id"],
        "name": e.get("family_name") or e["id"],
        "fa": e.get("family_display") or "",
        "category": e.get("category"),
        "persian": not e.get("persian_coverage_warning", False) and e.get("category") != "latin",
        "latin": e.get("category") == "latin",
        "variable": bool(e.get("variable")),
        "license": e.get("license"),
        "files": files,
    })

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps({"count": len(fams), "families": fams},
                          ensure_ascii=False, indent=1))
print(f"fonts.json: {len(fams)} families")
