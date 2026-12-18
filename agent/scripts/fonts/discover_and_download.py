#!/usr/bin/env python3
"""
discover_and_download.py (v2) — Font discovery, download, validation and cataloging.

Discovery strategy (in order):
  1. Awesome-Persian-Fonts machine-readable dataset (data/fonts.json, 83 fonts
     with license, source and download metadata). Fonts under OFL / GPL / Apache
     are downloaded (zip), extracted, validated and bundled with their license.
     BVL / unknown licenses are recorded as LOCAL_USE_ONLY and NOT bundled.
  2. Direct static TTF downloads for families where we want full weight sets
     (Vazirmatn, Estedad, Mikhak) from their official repositories.

Outputs:
  fonts/open/<category>/<family_id>/*.ttf   bundled font files
  fonts/licenses/<family_id>/*.txt|LICENSE  license text per family
  fonts/catalog/fonts.yaml                  central font catalog
  fonts/catalog/download_report.json        per-file report
"""
import hashlib
import io
import json
import re
import sys
import zipfile
import urllib.request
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
CATALOG_DIR = FONTS / "catalog"
LICENSES_DIR = FONTS / "licenses"
UA = {"User-Agent": "persian-graphic-designer-font-discovery/0.1"}

PERSIAN_CODEPOINTS = {
    "پ": 0x067E, "چ": 0x0686, "ژ": 0x0698, "گ": 0x06AF,
    "ک": 0x06A9, "ی": 0x06CC, "آ": 0x0622, "ء": 0x0621,
    "ZWNJ": 0x200C, "،": 0x060C,
}

OK_LICENSES = {"OFL", "GPL", "Apache"}          # clearly redistributable
UNBUNDLED_LICENSES = {"BVL"}                    # record only

CAT_MAP = {"Sans": "sans", "Serif": "serif", "Display": "display",
           "Nastaliq": "calligraphic", "Casual": "handwritten",
           "Pixel": "pixel", "Monospace": "monospace", "Decorative": "display"}

USAGE_BY_CAT = {
    "sans": ["body", "ui", "headlines"], "serif": ["body", "editorial"],
    "display": ["display-headlines", "posters"], "calligraphic": ["nastaliq", "poetry"],
    "handwritten": ["accents", "informal-headlines"], "pixel": ["experimental", "digital"],
    "monospace": ["code", "technical"],
}

# Extra full-weight direct downloads: (family_id, persian_name, category, repo@branch, dir, stem, weights)
DIRECT = [
    ("vazirmatn", "وزیرمتن", "sans", "rastikerdar/vazirmatn@master", "fonts/ttf", "Vazirmatn",
     ["Thin", "ExtraLight", "Light", "Regular", "Medium", "SemiBold", "Bold", "ExtraBold", "Black"]),
    ("estedad", "استعداد", "sans", "aminabedi68/Estedad@master", "fonts/ttf", "Estedad",
     ["Thin", "ExtraLight", "Light", "Regular", "Medium", "SemiBold", "Bold", "ExtraBold", "Black"]),
    ("mikhak", "میخک", "handwritten", "aminabedi68/Mikhak@master", "fonts/ttf", "Mikhak",
     ["Thin", "ExtraLight", "Light", "Regular", "Medium", "SemiBold", "Bold", "ExtraBold", "Black"]),
]


def fetch(url: str, timeout: int = 90) -> bytes:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def sh256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def inspect_bytes(blob: bytes) -> dict | None:
    """Open font bytes with fontTools and extract metadata. None if invalid."""
    try:
        ft = TTFont(io.BytesIO(blob), fontNumber=0, lazy=True)
        name = ft["name"]
        fam = name.getDebugName(16) or name.getDebugName(1)
        sub = name.getDebugName(17) or name.getDebugName(2)
        os2 = ft["OS/2"]
        axes = []
        if "fvar" in ft:
            axes = [{"tag": a.axisTag, "min": a.minValue, "default": a.defaultValue,
                     "max": a.maxValue} for a in ft["fvar"].axes]
        cmap = ft.getBestCmap()
        cov = {g: (cp in cmap) for g, cp in PERSIAN_CODEPOINTS.items()}
        out = {
            "family": fam, "subfamily": sub, "weight_class": os2.usWeightClass,
            "axes": axes, "glyph_count": ft["maxp"].numGlyphs,
            "persian_complete": all(cov.values()), "coverage": cov,
            "is_italic": (ft["head"].macStyle & 2) != 0,
        }
        ft.close()
        return out
    except Exception:
        return None


def norm_id(s: str) -> str:
    s = s.strip().lower().replace("_", "-")
    s = re.sub(r"[^a-z0-9-]+", "-", s)
    return re.sub(r"-+", "-", s).strip("-")


def extract_zip(blob: bytes, fam: dict, dest: Path, report_entry: dict) -> None:
    zf = zipfile.ZipFile(io.BytesIO(blob))
    lic_dir = LICENSES_DIR / fam["id"]
    lic_files = []
    font_count = 0
    for zi in zf.infolist():
        base = Path(zi.filename).name
        if not base or zi.is_dir():
            continue
        low = base.lower()
        if low.endswith((".ttf", ".otf")):
            blob2 = zf.read(zi)
            info = inspect_bytes(blob2)
            if not info:
                report_entry.setdefault("invalid", []).append(zi.filename)
                continue
            target = dest / base
            target.write_bytes(blob2)
            report_entry["files"].append({
                "zip_path": zi.filename, "file": f"{fam['cat']}/{fam['id']}/{base}",
                "sha256": sh256(blob2), "size": len(blob2),
                "family": info["family"], "subfamily": info["subfamily"],
                "weight_class": info["weight_class"], "axes": info["axes"],
                "glyph_count": info["glyph_count"], "persian_complete": info["persian_complete"],
                "is_italic": info["is_italic"],
            })
            font_count += 1
        elif low.endswith((".txt", ".md", "license")) and any(
                k in low for k in ("ofl", "license", "gpl", "copyright", "readme-fa-license", "font")):
            blob2 = zf.read(zi)
            lic_dir.mkdir(parents=True, exist_ok=True)
            (lic_dir / base).write_bytes(blob2)
            lic_files.append(base)
    report_entry["license_files"] = lic_files
    report_entry["font_count"] = font_count


def main() -> int:
    CATALOG_DIR.mkdir(parents=True, exist_ok=True)
    LICENSES_DIR.mkdir(parents=True, exist_ok=True)

    ds = json.loads(fetch(
        "https://cdn.jsdelivr.net/gh/alr-rashidi/Awesome-Persian-Fonts@main/data/fonts.json"
    ).decode("utf-8"))
    print(f"dataset: {len(ds)} fonts")

    report = {"bundled": [], "unbundled": [], "failed": []}
    catalog: list[dict] = []

    for e in ds:
        fid = norm_id(e["family"])
        lic = str(e.get("license", "")).strip()
        cat = CAT_MAP.get(e.get("style", {}).get("en", ""), "sans")
        display_fa = e.get("name", {}).get("fa") or e["family"]
        base = dict(
            id=fid, family_display=display_fa, family_name=e["family"],
            category=cat, designer=e.get("designer", {}).get("en"),
            description=e.get("description", {}).get("en"),
            license_dataset=lic,
            source=e.get("source-link") or e.get("download-link"),
            variable=bool(e.get("isVariable")), usage=USAGE_BY_CAT.get(cat, []),
        )
        print(f"\n== {fid} [{lic}] ==")

        if lic not in OK_LICENSES:
            base.update(bundled=False, license_status="LOCAL_USE_ONLY",
                        note=f"License '{lic}' redistribution terms not established; not bundled. Download locally from source.")
            catalog.append(base)
            report["unbundled"].append({"id": fid, "reason": f"license: {lic}"})
            continue

        entry = dict(base, bundled=True, files=[], license_status=None)
        dest = OPEN_DIR / cat / fid
        dest.mkdir(parents=True, exist_ok=True)

        # 1) try the dataset zip (contains fonts + license files)
        zip_url = (e.get("download-link") or "").replace(
            "github.com/alr-rashidi/Awesome-Persian-Fonts/raw/",
            "raw.githubusercontent.com/alr-rashidi/Awesome-Persian-Fonts/")
        got_zip = False
        if zip_url and "Awesome-Persian-Fonts" in zip_url:
            try:
                blob = fetch(zip_url)
                extract_zip(blob, {"id": fid, "cat": cat}, dest, entry)
                got_zip = entry.get("font_count", 0) > 0
                if got_zip:
                    print(f"  + zip ok ({entry['font_count']} fonts, {len(entry.get('license_files', []))} license files)")
            except Exception as ex:
                print(f"  ! zip failed: {ex}")
        # 2) fallback: woff2 CDN url, decompress to ttf
        if not got_zip and e.get("woff2"):
            try:
                w2 = fetch(e["woff2"])
                info = inspect_bytes(w2)
                if info:
                    from fontTools.ttLib.woff2 import decompress as w2dec
                    # build a fontTools font from woff2 bytes
                    buf = io.BytesIO(w2)
                    f = TTFont(buf)
                    out = io.BytesIO()
                    f.flavor = None
                    f.save(out)
                    blob = out.getvalue()
                    fname = f"{e['family'].replace(' ', '')}-Regular.ttf"
                    (dest / fname).write_bytes(blob)
                    entry["files"].append({
                        "file": f"{cat}/{fid}/{fname}", "sha256": sh256(blob),
                        "size": len(blob), "family": info["family"],
                        "subfamily": info["subfamily"], "weight_class": info["weight_class"],
                        "axes": info["axes"], "glyph_count": info["glyph_count"],
                        "persian_complete": info["persian_complete"], "is_italic": info["is_italic"],
                    })
                    print(f"  + woff2 fallback ok ({fname})")
            except Exception as ex:
                print(f"  ! woff2 fallback failed: {ex}")

        if entry["files"]:
            entry["downloaded"] = True
            entry["license"] = {"OFL": "OFL-1.1", "GPL": "GPL-2.0-or-later (font license)",
                                "Apache": "Apache-2.0"}[lic]
            entry["license_status"] = (
                f"OPEN_REDISTRIBUTABLE — {lic} font; redistributed with the license files shipped in the source archive."
                if entry.get("license_files") else
                f"OPEN_REDISTRIBUTABLE — {lic} font per Awesome-Persian-Fonts dataset metadata.")
            f0 = entry["files"][0]
            entry["family_name"] = f0.get("family")
            wr = [f["weight_class"] for f in entry["files"] if not f.get("is_italic")]
            entry["weights"] = sorted(set(wr))
            entry["variable"] = bool(f0.get("axes")) or base["variable"]
            entry["axes"] = f0.get("axes", [])
            fa_ok = all(f.get("persian_complete") for f in entry["files"])
            entry["language_support"] = (["fa", "ar", "en"] if fa_ok else ["ar", "en"])
            entry["persian_coverage_warning"] = not fa_ok
            entry["files_count"] = len(entry["files"])
            print(f"  -> bundled, fa={'Y' if fa_ok else 'PARTIAL'}")
        else:
            entry["bundled"] = False
            entry["license_status"] = "REVIEW_REQUIRED"
            entry["note"] = "Download failed from all sources; recorded for manual retry."
            report["failed"].append({"id": fid, "error": "no files acquired"})
            print("  ! FAILED to acquire")
        catalog.append(entry)
        report["bundled"].append({"id": fid, "ok": bool(entry.get("downloaded"))})

    # --- direct full-weight downloads (override dataset entries if present) ---
    for fid, fa_name, cat, repo_dir, subpath, stem, weights in DIRECT:
        user_repo, branch = repo_dir.split("@")
        dest = OPEN_DIR / cat / fid
        dest.mkdir(parents=True, exist_ok=True)
        print(f"\n== direct {fid} ==")
        files = []
        for w in weights:
            name = f"{stem}-{w}.ttf" if w != "Regular" else f"{stem}-Regular.ttf"
            url = f"https://raw.githubusercontent.com/{user_repo}/{branch}/{subpath}/{name}"
            try:
                blob = fetch(url)
                info = inspect_bytes(blob)
                if not info:
                    raise ValueError("invalid font")
                (dest / name).write_bytes(blob)
                files.append({
                    "file": f"{cat}/{fid}/{name}", "sha256": sh256(blob), "size": len(blob),
                    "family": info["family"], "subfamily": info["subfamily"],
                    "weight_class": info["weight_class"], "axes": info["axes"],
                    "glyph_count": info["glyph_count"], "persian_complete": info["persian_complete"],
                    "is_italic": info["is_italic"],
                })
                print(f"  + {name}")
            except Exception as ex:
                print(f"  ! {name}: {ex}")
        # license
        lic_ok = None
        for lic_name in ("OFL.txt", "LICENSE", "LICENSE.txt", "Copyright.txt"):
            try:
                blob = fetch(f"https://raw.githubusercontent.com/{user_repo}/{branch}/{lic_name}")
                lp = LICENSES_DIR / fid
                lp.mkdir(parents=True, exist_ok=True)
                (lp / lic_name).write_bytes(blob)
                lic_ok = lic_name
                break
            except Exception:
                continue
        # merge/override catalog entry
        cat_entry = next((c for c in catalog if c["id"] == fid), None)
        if files:
            meta = {
                "id": fid, "family_display": fa_name, "category": cat, "bundled": True,
                "family_name": files[0]["family"], "source": f"https://github.com/{user_repo}",
                "license": "OFL-1.1", "license_status": "OPEN_REDISTRIBUTABLE (SIL OFL 1.1 license file downloaded from official repo)",
                "license_file": f"{fid}/{lic_ok}" if lic_ok else None,
                "files": files, "files_count": len(files),
                "weights": sorted({f["weight_class"] for f in files}),
                "variable": any(f.get("axes") for f in files), "axes": files[0]["axes"],
                "usage": USAGE_BY_CAT[cat], "downloaded": True,
                "language_support": ["fa", "ar", "en"] if all(f["persian_complete"] for f in files) else ["ar", "en"],
                "persian_coverage_warning": not all(f["persian_complete"] for f in files),
            }
            if cat_entry:
                cat_entry.update(meta)
            else:
                catalog.append(meta)
            print(f"  -> {len(files)} static weights + license={lic_ok}")

    CATALOG_DIR.mkdir(parents=True, exist_ok=True)
    (CATALOG_DIR / "download_report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2))
    if yaml:
        (CATALOG_DIR / "fonts.yaml").write_text(
            yaml.safe_dump(catalog, allow_unicode=True, sort_keys=False, width=120))
    else:
        (CATALOG_DIR / "fonts.yaml").write_text(json.dumps(catalog, ensure_ascii=False, indent=2))
    ok = sum(1 for c in catalog if c.get("bundled") and c.get("downloaded"))
    total_files = sum(len(c.get("files", [])) for c in catalog)
    print(f"\nDONE: {ok} families bundled, {total_files} font files, "
          f"{len(report['unbundled'])} unbundled (license), {len(report['failed'])} failed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
