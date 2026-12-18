#!/usr/bin/env python3
"""recheck_coverage.py — Recompute Persian coverage excluding ZWNJ from the
hard requirement. ZWNJ (U+200C) is frequently absent from cmap while shaping
(GSUB contextual insertion) still works correctly in browsers; it is tracked
separately as `zwnj_in_cmap`. Updates fonts/catalog/fonts.yaml in place."""
import io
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

catalog = yaml.safe_load(open(CAT))
changed = 0
for e in catalog:
    if not (e.get("bundled") and e.get("downloaded")):
        continue
    vals = []
    zwnj_all = True
    for f in e.get("files", []):
        p = ROOT / "resources/fonts/open" / f["file"]
        try:
            ft = TTFont(str(p), fontNumber=0, lazy=True)
            cmap = ft.getBestCmap()
            vals.append(all(cp in cmap for cp in LETTERS))
            zwnj_all &= (0x200C in cmap)
            ft.close()
        except Exception:
            vals.append(False)
    if not vals:
        continue
    ok = all(vals)
    e["persian_complete"] = ok
    e["zwnj_in_cmap"] = zwnj_all
    e["persian_coverage_warning"] = not ok
    e["language_support"] = ["fa", "ar", "en"] if ok else ["ar", "en"]
    changed += 1

CAT.write_text(yaml.safe_dump(catalog, allow_unicode=True, sort_keys=False, width=120))
bundled = sum(1 for e in catalog if e.get("bundled") and e.get("downloaded"))
warn = [e["id"] for e in catalog if e.get("bundled") and e.get("downloaded") and e.get("persian_coverage_warning")]
print(f"rechecked {changed} bundled families; total {bundled}")
print("true coverage warnings (missing Persian letters):", warn)
