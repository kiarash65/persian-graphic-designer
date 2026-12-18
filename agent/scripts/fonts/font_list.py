#!/usr/bin/env python3
"""font_list.py — List bundled/local fonts from the catalog.

  python3 scripts/fonts/font_list.py [--cat sans|serif|display|calligraphic|handwritten|pixel|monospace]
      [--ready] [--json] [--with-usage headlines+body]
"""
import argparse
import json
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
CAT = ROOT / "resources/fonts/catalog/fonts.yaml"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cat")
    ap.add_argument("--ready", action="store_true", help="only bundled fonts")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--with-usage", dest="usage")
    args = ap.parse_args()

    catalog = yaml.safe_load(open(CAT))
    rows = []
    for e in catalog:
        if args.cat and e.get("category") != args.cat:
            continue
        if args.ready and not (e.get("bundled") and e.get("downloaded")):
            continue
        if args.usage and args.usage.split("+")[0] not in (e.get("usage") or []):
            continue
        rows.append({
            "id": e["id"], "family": e.get("family_display") or e.get("family_name"),
            "category": e.get("category"), "license": e.get("license"),
            "status": e.get("license_status", "")[:60],
            "weights": e.get("weights", []), "variable": e.get("variable", False),
            "usage": e.get("usage", []),
            "persian": not e.get("persian_coverage_warning", False),
        })
    if args.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
        return 0
    print(f"{'id':<22}{'fa name':<16}{'cat':<13}{'license':<10}{'wghts':<12}persian")
    for r in rows:
        w = f"{min(r['weights'])}-{max(r['weights'])}" if r["weights"] else "-"
        print(f"{r['id']:<22}{r['family'] or '':<16}{r['category']:<13}{r['license'] or '-':<10}{w:<12}{'✓' if r['persian'] else '⚠'}")
    print(f"\n{len(rows)} families (catalog: {CAT})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
