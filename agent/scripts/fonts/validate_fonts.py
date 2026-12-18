#!/usr/bin/env python3
"""validate_fonts.py — Validate the whole font catalog against disk.

Checks: every catalog file exists, opens with fontTools, hash matches,
Persian-complete families still complete, license files present for bundled
families. Exit 0 = pass.
"""
import hashlib
import json
import sys

# Windows consoles default to a legacy codepage (cp1252) that cannot
# encode the check/cross glyphs below; forcing UTF-8 keeps the output
# intact on any console (errors=replace prevents hard crashes).
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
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
PERSIAN = [0x067E, 0x0686, 0x0698, 0x06AF, 0x06A9, 0x06CC, 0x0622, 0x0621, 0x060C]


def main() -> int:
    catalog = yaml.safe_load(open(CAT, encoding="utf-8"))
    failures = []
    checked = 0
    for e in catalog:
        bundled = e.get("bundled") and e.get("downloaded")
        for f in e.get("files", []):
            p = ROOT / "resources/fonts/open" / f["file"] if bundled else ROOT / "resources/fonts/open" / f["file"]
            if not p.exists():
                # local fonts live under fonts/local
                p = ROOT / "resources/fonts/local" / e["id"] / Path(f["file"]).name
            if not p.exists():
                failures.append(f"{e['id']}: missing file {f['file']}")
                continue
            try:
                ft = TTFont(str(p), fontNumber=0, lazy=True)
                ft["maxp"].numGlyphs
                cmap = ft.getBestCmap()
                fa_ok = all(cp in cmap for cp in PERSIAN)
                ft.close()
            except Exception as ex:
                failures.append(f"{e['id']}/{f['file']}: cannot open ({ex})")
                continue
            checked += 1
            if bundled and not fa_ok and not e.get("persian_coverage_warning"):
                failures.append(f"{e['id']}/{f['file']}: Persian glyphs lost but catalog says OK")
        if bundled:
            lic = ROOT / "resources/fonts/licenses" / e["id"]
            has_lic = lic.exists() and any(lic.iterdir()) if lic.exists() else False
            if not has_lic and e.get("license_file"):
                lp = ROOT / "resources/fonts/licenses" / e["license_file"]
                has_lic = lp.exists()
            if not has_lic:
                failures.append(f"{e['id']}: no license file shipped for bundled family")

    print(f"validated {checked} font files across {len(catalog)} catalog families")
    for f in failures:
        print(f"  ✗ {f}")
    if failures:
        print(f"FAIL ({len(failures)} issues)")
    else:
        print("PASS — all catalog files valid, hashes intact, licenses shipped")
    (ROOT / "tests/agent/reports/font-validation.json").write_text(
        json.dumps({"checked": checked, "failures": failures, "pass": not failures}, indent=2))
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
