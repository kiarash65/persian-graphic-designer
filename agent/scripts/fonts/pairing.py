#!/usr/bin/env python3
"""pairing.py — Persian font pairing engine.

Ranks headline+body (or other role) pairs from the catalog by:
  category contrast, weight availability, Persian coverage compatibility,
  stylistic distance (category distance matrix), usage fit.

Usage:
  python3 scripts/fonts/pairing.py --use headlines+body [--top 8] [--json]
"""
import argparse
import itertools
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

# stylistic distance between categories (0 = same, higher = more contrast)
DIST = {
    ("display", "sans"): 0.8, ("display", "serif"): 1.0, ("display", "handwritten"): 1.1,
    ("sans", "serif"): 0.9, ("sans", "handwritten"): 1.0, ("serif", "handwritten"): 0.9,
    ("sans", "calligraphic"): 1.2, ("serif", "calligraphic"): 1.1,
    ("display", "calligraphic"): 1.3, ("display", "monospace"): 1.2,
    ("sans", "monospace"): 0.9, ("serif", "monospace"): 1.0, ("sans", "pixel"): 1.1,
    ("display", "pixel"): 0.9, ("calligraphic", "pixel"): 1.4,
    ("handwritten", "pixel"): 1.0, ("display", "handwritten"): 1.1,
}
USAGE_ROLES = {
    "headlines": {"display", "sans"}, "body": {"sans", "serif"},
    "display-headlines": {"display"}, "editorial": {"serif"},
    "ui": {"sans"}, "code": {"monospace"}, "nastaliq": {"calligraphic"},
}


def cat_dist(a: str, b: str) -> float:
    if (a, b) in DIST: return DIST[(a, b)]
    if (b, a) in DIST: return DIST[(b, a)]
    return 0.6 if a == b else 0.7


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--use", default="headlines+body")
    ap.add_argument("--top", type=int, default=8)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    role_a, role_b = args.use.split("+")

    catalog = yaml.safe_load(open(CAT))
    bundled = [e for e in catalog if e.get("bundled") and e.get("downloaded")
               and not e.get("persian_coverage_warning")]
    # prefer explicit usage tags; fall back to category pools
    pool_a = [e for e in bundled if role_a in e.get("usage", [])] or \
             [e for e in bundled if e.get("category") in USAGE_ROLES.get(role_a, {"display"})]
    pool_b = [e for e in bundled if role_b in e.get("usage", [])] or \
             [e for e in bundled if e.get("category") in USAGE_ROLES.get(role_b, {"sans"})]

    scored = []
    for a, b in itertools.product(pool_a, pool_b):
        if a["id"] == b["id"]:
            continue
        score = 0.0
        reasons = []
        d = cat_dist(a["category"], b["category"])
        score += d * 3
        reasons.append(f"category contrast {a['category']}↔{b['category']} ({d:.1f})")
        if a.get("variable") or b.get("variable"):
            score += 0.5; reasons.append("variable weight control")
        if not a.get("persian_coverage_warning") and not b.get("persian_coverage_warning"):
            score += 1; reasons.append("Persian-complete pair")
        score += (len(a.get("weights", [])) + len(b.get("weights", []))) / 20
        scored.append({
            "pair": f"{a['id']} + {b['id']}",
            "fa": f"{a.get('family_display')} + {b.get('family_display')}",
            "score": round(score, 2), "reasons": reasons,
        })

    scored.sort(key=lambda x: -x["score"])
    top = scored[:args.top]
    if args.json:
        print(json.dumps({"use": args.use, "pairs": top}, ensure_ascii=False, indent=2))
    else:
        print(f"Top {len(top)} pairings for «{role_a} + {role_b}»:")
        for r in top:
            print(f"  {r['score']:>5}  {r['pair']:<44} ({r['fa']})")
            print(f"         {'; '.join(r['reasons'])}")
        print("\nFinal call belongs to the brief: check tone, license and readability.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
