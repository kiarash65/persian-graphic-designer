#!/usr/bin/env python3
"""fill_gaps.py — recover font families the main download missed.

1. Google Fonts fallback for lalezar / jomhuria / katibeh (direct TTFs).
2. URL-encoded zip fetch for xb-shafigh-kurd / xb-shafigh-uzbek (spaces in path).
3. Downgrade unrecoverable families to LOCAL_USE_ONLY with source links.
Then rewrites fonts/catalog/fonts.yaml and prints a summary.
"""
import io
import json
import sys
import urllib.request
import urllib.parse
import zipfile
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
FONTS = ROOT / "resources/fonts"
OPEN_DIR = FONTS / "open"
LICENSES_DIR = FONTS / "licenses"
UA = {"User-Agent": "persian-graphic-designer-font-discovery/0.1"}

PERSIAN = [0x067E, 0x0686, 0x0698, 0x06AF, 0x06A9, 0x06CC, 0x0622, 0x0621, 0x200C, 0x060C]

GF_FALLBACK = {
    "lalezar": ("display", "https://cdn.jsdelivr.net/gh/google/fonts@main/ofl/lalezar/Lalezar-Regular.ttf"),
    "jomhuria": ("display", "https://cdn.jsdelivr.net/gh/google/fonts@main/ofl/jomhuria/Jomhuria-Regular.ttf"),
    "katibeh": ("display", "https://cdn.jsdelivr.net/gh/google/fonts@main/ofl/katibeh/Katibeh-Regular.ttf"),
}
ZIP_FIX = {
    "xb-shafigh-kurd": ("https://raw.githubusercontent.com/alr-rashidi/Awesome-Persian-Fonts/main/data/font-files/Shafigh%20Kurd.zip", "serif"),
    "xb-shafigh-uzbek": ("https://raw.githubusercontent.com/alr-rashidi/Awesome-Persian-Fonts/main/data/font-files/Shafigh%20Uzbek.zip", "serif"),
}
GIVE_UP = {
    "elham": "https://github.com/alr-rashidi/Awesome-Persian-Fonts",
    "homa": "https://github.com/alr-rashidi/Awesome-Persian-Fonts",
    "noqte": "https://github.com/alr-rashidi/Awesome-Persian-Fonts",
    "mim-bold": "https://github.com/alr-rashidi/Awesome-Persian-Fonts",
    "fandogh": "https://github.com/alr-rashidi/Awesome-Persian-Fonts",
}


def fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=90) as r:
        return r.read()


def inspect(blob: bytes):
    try:
        ft = TTFont(io.BytesIO(blob), fontNumber=0, lazy=True)
        n = ft["name"]
        cmap = ft.getBestCmap()
        out = {
            "family": n.getDebugName(16) or n.getDebugName(1),
            "subfamily": n.getDebugName(17) or n.getDebugName(2),
            "weight_class": ft["OS/2"].usWeightClass,
            "glyph_count": ft["maxp"].numGlyphs,
            "persian_complete": all(cp in cmap for cp in PERSIAN),
            "is_italic": (ft["head"].macStyle & 2) != 0,
        }
        ft.close()
        return out
    except Exception:
        return None


def add_gf(cid, cat, url, catalog):
    blob = fetch(url)
    info = inspect(blob)
    if not info:
        return False
    dest = OPEN_DIR / cat / cid
    dest.mkdir(parents=True, exist_ok=True)
    fname = Path(url).name
    (dest / fname).write_bytes(blob)
    import hashlib
    entry = next((e for e in catalog if e["id"] == cid), None) or {}
    entry.update({
        "id": cid, "bundled": True, "downloaded": True, "category": cat,
        "family_display": {"lalezar": "لاله‌زار", "jomhuria": "جمهوریا", "katibeh": "کتیبه"}[cid],
        "family_name": info["family"], "source": "https://github.com/google/fonts",
        "license": "OFL-1.1",
        "license_status": "OPEN_REDISTRIBUTABLE (SIL OFL 1.1, google/fonts ofl/)",
        "files": [{"file": f"{cat}/{cid}/{fname}",
                   "sha256": hashlib.sha256(blob).hexdigest(), "size": len(blob),
                   **info, "axes": []}],
        "files_count": 1, "weights": [info["weight_class"]], "variable": False,
        "usage": ["display-headlines", "posters"],
        "language_support": ["fa", "ar", "en"] if info["persian_complete"] else ["ar", "en"],
        "persian_coverage_warning": not info["persian_complete"],
    })
    if not next((e for e in catalog if e["id"] == cid), None):
        catalog.append(entry)
    print(f"  + {cid} from google/fonts ({info['glyph_count']} glyphs, fa={info['persian_complete']})")
    return True


def add_zip(cid, url, cat, catalog):
    blob = fetch(url)
    zf = zipfile.ZipFile(io.BytesIO(blob))
    dest = OPEN_DIR / cat / cid
    dest.mkdir(parents=True, exist_ok=True)
    files = []
    lics = []
    for zi in zf.infolist():
        base = Path(zi.filename).name
        if not base or zi.is_dir():
            continue
        low = base.lower()
        if low.endswith((".ttf", ".otf")):
            b2 = zf.read(zi)
            info = inspect(b2)
            if not info:
                continue
            (dest / base).write_bytes(b2)
            import hashlib
            files.append({"file": f"{cat}/{cid}/{base}",
                          "sha256": hashlib.sha256(b2).hexdigest(), "size": len(b2),
                          **info, "axes": []})
        elif any(k in low for k in ("ofl", "license", "gpl", "copyright")):
            lp = LICENSES_DIR / cid
            lp.mkdir(parents=True, exist_ok=True)
            (lp / base).write_bytes(zf.read(zi))
            lics.append(base)
    if not files:
        return False
    entry = next((e for e in catalog if e["id"] == cid), None) or {}
    entry.update({
        "id": cid, "bundled": True, "downloaded": True, "category": cat,
        "bundled": True, "license_dataset": "GPL",
        "license": "GPL-2.0-or-later (font license)",
        "license_status": "OPEN_REDISTRIBUTABLE — GPL font; license files shipped in source archive.",
        "license_files": lics,
        "source": "https://github.com/alr-rashidi/Awesome-Persian-Fonts (fontlibrary.org originals)",
        "files": files, "files_count": len(files),
        "weights": sorted({f["weight_class"] for f in files}),
        "family_name": files[0]["family"],
        "variable": False, "usage": ["body", "editorial"],
        "language_support": ["fa", "ar", "en"] if all(f["persian_complete"] for f in files) else ["ar", "en"],
        "persian_coverage_warning": not all(f["persian_complete"] for f in files),
    })
    if not next((e for e in catalog if e["id"] == cid), None):
        catalog.append(entry)
    print(f"  + {cid} zip ok ({len(files)} fonts, {len(lics)} license files)")
    return True


def main() -> int:
    cat_path = ROOT / "resources/fonts/catalog/fonts.yaml"
    catalog = yaml.safe_load(open(cat_path)) if yaml else json.load(open(cat_path))
    report = json.load(open(ROOT / "resources/fonts/catalog/download_report.json"))

    for cid, (cat, url) in GF_FALLBACK.items():
        try:
            if not add_gf(cid, cat, url, catalog):
                print(f"  ! {cid}: invalid font from GF")
        except Exception as ex:
            print(f"  ! {cid}: {ex}")

    for cid, (url, cat) in ZIP_FIX.items():
        try:
            if not add_zip(cid, url, cat, catalog):
                print(f"  ! {cid}: no fonts in zip")
        except Exception as ex:
            print(f"  ! {cid}: {ex}")

    for cid, src in GIVE_UP.items():
        entry = next((e for e in catalog if e["id"] == cid), None)
        if entry and not entry.get("downloaded"):
            entry.update(bundled=False, downloaded=False,
                         license_status="LOCAL_USE_ONLY",
                         note=f"Download source broken at build time; not bundled. Get it manually from {src}.")
            print(f"  - {cid} -> LOCAL_USE_ONLY")

    if yaml:
        cat_path.write_text(yaml.safe_dump(catalog, allow_unicode=True, sort_keys=False, width=120))
    else:
        cat_path.write_text(json.dumps(catalog, ensure_ascii=False, indent=2))
    bundled = sum(1 for e in catalog if e.get("bundled") and e.get("downloaded"))
    print(f"\nDONE: {bundled} families bundled total")
    return 0


if __name__ == "__main__":
    sys.exit(main())
