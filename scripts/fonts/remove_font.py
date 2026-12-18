#!/usr/bin/env python3
"""remove_font.py — font:remove. Moves a family's files to fonts/incoming/trash/
(never hard-deletes user files) and removes its catalog entry.

Usage: python3 scripts/fonts/remove_font.py --family <id> [--confirm]
Without --confirm it only lists what would be removed."""
import argparse
import json
import shutil
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
CAT = ROOT / "fonts/catalog/fonts.yaml"
TRASH = ROOT / "fonts/incoming/trash"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--family", required=True)
    ap.add_argument("--confirm", action="store_true")
    args = ap.parse_args()
    fid = args.family

    catalog = yaml.safe_load(open(CAT))
    entry = next((e for e in catalog if e["id"] == fid), None)
    if not entry:
        print(f"family '{fid}' not in catalog", file=sys.stderr)
        return 2

    if not args.confirm:
        print("would remove (run again with --confirm):")
        for f in entry.get("files", []):
            print(f"  - fonts/open/{f['file']}" if not entry.get("local") else f"  - fonts/{f['file']}")
        return 0

    TRASH.mkdir(parents=True, exist_ok=True)
    moved = 0
    for f in entry.get("files", []):
        src = ROOT / ("fonts/open" if not entry.get("local") else "fonts") / f["file"] \
            if entry.get("local") else ROOT / "fonts/open" / f["file"]
        if src.exists():
            shutil.move(str(src), TRASH / src.name)
            moved += 1
    catalog = [e for e in catalog if e["id"] != fid]
    CAT.write_text(yaml.safe_dump(catalog, allow_unicode=True, sort_keys=False, width=120))
    print(f"family '{fid}' removed from catalog; {moved} file(s) moved to fonts/incoming/trash/ (originals preserved)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
