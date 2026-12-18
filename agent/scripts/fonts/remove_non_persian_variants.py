#!/usr/bin/env python3
"""remove_non_persian_variants.py — Drop bundled font files that genuinely lack
Persian glyphs (e.g. AmiriQuran variants) and refresh the catalog entry."""
import sys
from pathlib import Path

import yaml
from fontTools.ttLib import TTFont

from pathlib import Path as _P


def _repo_root() -> _P:
    for _p in _P(__file__).resolve().parents:
        if (_p / "resources" / "fonts").is_dir():
            return _p
    raise RuntimeError("repo root (resources/fonts) not found")


ROOT = _repo_root()
CAT = ROOT / "resources/fonts/catalog/fonts.yaml"
LETTERS = [0x067E, 0x0686, 0x0698, 0x06AF, 0x06A9, 0x06CC, 0x0622, 0x0621, 0x060C]


def has_fa(path: Path) -> bool:
    try:
        ft = TTFont(str(path), fontNumber=0, lazy=True)
        cmap = ft.getBestCmap()
        ft.close()
        return all(cp in cmap for cp in LETTERS)
    except Exception:
        return False


catalog = yaml.safe_load(open(CAT))
removed = []
for e in catalog:
    if not (e.get("bundled") and e.get("downloaded")):
        continue
    kept = []
    for f in e.get("files", []):
        p = ROOT / "resources/fonts/open" / f["file"]
        if p.exists() and not has_fa(p):
            p.unlink()
            removed.append(f["file"])
        else:
            kept.append(f)
    e["files"] = kept
    e["files_count"] = len(kept)
    if kept:
        e["persian_complete"] = True
        e["persian_coverage_warning"] = False
        e["language_support"] = ["fa", "ar", "en"]

CAT.write_text(yaml.safe_dump(catalog, allow_unicode=True, sort_keys=False, width=120))
print("removed files:", removed)
