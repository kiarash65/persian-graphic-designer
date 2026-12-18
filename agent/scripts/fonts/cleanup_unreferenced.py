#!/usr/bin/env python3
"""cleanup_unreferenced.py — Remove font files on disk that are not referenced
by fonts/catalog/fonts.yaml (keeps the repo exactly in sync with the catalog)."""
import sys
from pathlib import Path

import yaml

from pathlib import Path as _P


def _repo_root() -> _P:
    for _p in _P(__file__).resolve().parents:
        if (_p / "resources" / "fonts").is_dir():
            return _p
    raise RuntimeError("repo root (resources/fonts) not found")


ROOT = _repo_root()
catalog = yaml.safe_load(open(ROOT / "resources/fonts/catalog/fonts.yaml"))
referenced = set()
for e in catalog:
    for f in e.get("files", []):
        referenced.add(f["file"].lower())

removed, kept = 0, 0
for p in (ROOT / "resources/fonts/open").rglob("*"):
    if p.suffix.lower() in (".ttf", ".otf"):
        rel = str(p.relative_to(ROOT / "resources/fonts/open")).lower()
        if rel not in referenced:
            p.unlink()
            removed += 1
        else:
            kept += 1
print(f"kept {kept} referenced files, removed {removed} unreferenced files")
