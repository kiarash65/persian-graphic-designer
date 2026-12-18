#!/usr/bin/env python3
"""cleanup_unreferenced.py — Remove font files on disk that are not referenced
by fonts/catalog/fonts.yaml (keeps the repo exactly in sync with the catalog)."""
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
catalog = yaml.safe_load(open(ROOT / "fonts/catalog/fonts.yaml"))
referenced = set()
for e in catalog:
    for f in e.get("files", []):
        referenced.add(f["file"].lower())

removed, kept = 0, 0
for p in (ROOT / "fonts/open").rglob("*"):
    if p.suffix.lower() in (".ttf", ".otf"):
        rel = str(p.relative_to(ROOT / "fonts/open")).lower()
        if rel not in referenced:
            p.unlink()
            removed += 1
        else:
            kept += 1
print(f"kept {kept} referenced files, removed {removed} unreferenced files")
