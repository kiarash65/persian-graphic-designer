#!/usr/bin/env python3
"""import_font.py — Font importer (font:add / font:scan).

Reads TTF/OTF/WOFF/WOFF2 files, extracts family/subfamily/weight/style/axes,
checks Persian coverage, detects duplicates and malformed files, generates a
catalog entry (license_status: USER_SUPPLIED unless license text accompanies
the file), copies to fonts/local/<id>/ and prints a summary.

Usage:
  python3 scripts/fonts/import_font.py <file-or-dir> [--name myfont]
"""
import argparse
import hashlib
import io
import json
import shutil
import sys
from pathlib import Path

from fontTools.ttLib import TTFont

try:
    import yaml
except ImportError:
    yaml = None

from pathlib import Path as _P


def _repo_root() -> _P:
    for _p in _P(__file__).resolve().parents:
        if (_p / "resources" / "fonts").is_dir():
            return _p
    raise RuntimeError("repo root (resources/fonts) not found")


ROOT = _repo_root()
LOCAL = ROOT / "resources/fonts/local"
CAT = ROOT / "resources/fonts/catalog/fonts.yaml"
PERSIAN = [0x067E, 0x0686, 0x0698, 0x06AF, 0x06A9, 0x06CC, 0x0622, 0x0621, 0x060C]


def slugify(s: str) -> str:
    import re
    s = re.sub(r"[^a-zA-Z0-9-]+", "-", s.strip().lower())
    return re.sub(r"-+", "-", s).strip("-") or "font"


def inspect(path: Path) -> dict | None:
    try:
        ft = TTFont(str(path), fontNumber=0, lazy=True)
        name = ft["name"]
        fam = name.getDebugName(16) or name.getDebugName(1)
        sub = name.getDebugName(17) or name.getDebugName(2)
        cmap = ft.getBestCmap()
        axes = []
        if "fvar" in ft:
            axes = [{"tag": a.axisTag, "min": a.minValue, "max": a.maxValue} for a in ft["fvar"].axes]
        info = {
            "family": fam, "subfamily": sub,
            "weight_class": ft["OS/2"].usWeightClass,
            "glyph_count": ft["maxp"].numGlyphs,
            "persian": all(cp in cmap for cp in PERSIAN),
            "axes": axes,
            "copyright": name.getDebugName(0),
        }
        ft.close()
        return info
    except Exception as e:
        return None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--name")
    args = ap.parse_args()
    p = Path(args.path)
    files = []
    if p.is_dir():
        files = [f for f in sorted(p.rglob("*")) if f.suffix.lower() in (".ttf", ".otf", ".woff", ".woff2")]
    elif p.exists():
        files = [p]
    if not files:
        print("no font files found", file=sys.stderr)
        return 2

    catalog = yaml.safe_load(open(CAT)) if yaml else json.load(open(CAT))
    known_ids = {e["id"] for e in catalog}
    known_hashes = set()
    for e in catalog:
        for f in e.get("files", []):
            known_hashes.add(f.get("sha256"))

    LOCAL.mkdir(parents=True, exist_ok=True)
    added = []
    for f in files:
        info = inspect(f)
        if not info:
            print(f"✗ malformed font (skipped): {f.name}")
            continue
        h = hashlib.sha256(f.read_bytes()).hexdigest()
        fam_id = slugify(args.name or info["family"] or f.stem)
        if h in known_hashes:
            print(f"⚠ duplicate of an already-registered font file: {f.name} (family {info['family']}) — skipped")
            continue
        dest_dir = LOCAL / fam_id
        dest_dir.mkdir(parents=True, exist_ok=True)
        dest = dest_dir / f.name
        # never overwrite an existing family file silently
        if dest.exists():
            print(f"⚠ {dest.name} already exists in {fam_id} — keeping existing, original stays at {f}")
            continue
        shutil.copy2(f, dest)
        # find license text beside the file — a bare TXT is NOT proof: it must
        # actually contain a known license signature (OFL/GPL/Apache/MIT/CC)
        lic = False
        KNOWN = ("SIL OPEN FONT LICENSE", "OPEN FONT LICENSE", "GNU GENERAL PUBLIC",
                 "Apache License", "MIT License", "Copyright (c)", "Attribution 4.0",
                 "CC-BY", "creative commons")
        for cand in sorted(font_dir.glob("*.txt")) + sorted(font_dir.glob("*.md")):
            head = cand.read_text(encoding="utf-8", errors="ignore")[:4000].lower()
            if any(sig.lower() in head for sig in KNOWN):
                lic = True
                break
        "license_status": "OPEN_REDISTRIBUTABLE (license text supplied with file)" if lic
                              else "USER_SUPPLIED — license not verified; stays in fonts/local (git-ignored)",
            "source": f"imported from {f}", "files": [{
                "file": f"local/{fam_id}/{f.name}", "sha256": h,
                "family": info["family"], "subfamily": info["subfamily"],
                "weight_class": info["weight_class"], "glyph_count": info["glyph_count"],
                "persian_complete": info["persian"], "axes": info["axes"], "size": f.stat().st_size,
            }], "files_count": 1,
            "weights": [info["weight_class"]], "variable": bool(info["axes"]),
            "usage": ["body", "headlines"], "local": True,
        }
        existing = next((e for e in catalog if e["id"] == fam_id), None)
        if existing:
            existing["files"] = existing.get("files", []) + entry["files"]
            existing["files_count"] = len(existing["files"])
            existing["weights"] = sorted(set(existing.get("weights", []) + entry["weights"]))
        else:
            catalog.append(entry)
        added.append((fam_id, info))
        print(f"+ {f.name} → fonts/local/{fam_id}/  family={info['family']} weight={info['weight_class']} "
              f"persian={'✓' if info['persian'] else '✗'} axes={[a['tag'] for a in info['axes']]} "
              f"license={'supplied' if lic else 'UNKNOWN (USER_SUPPLIED)'}")

    if yaml:
        CAT.write_text(yaml.safe_dump(catalog, allow_unicode=True, sort_keys=False, width=120))
    else:
        CAT.write_text(json.dumps(catalog, ensure_ascii=False, indent=2))
    print(f"\n{len(added)} file(s) registered in catalog. Specimen: python3 scripts/fonts/build_specimens.py --family {added[0][0] if added else ''}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
