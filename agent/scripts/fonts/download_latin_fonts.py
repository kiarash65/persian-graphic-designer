#!/usr/bin/env python3
"""download_latin_fonts.py — Fetch the 12 English complementary families listed
in the v2 brief from google/fonts (OFL-verified), validate with fontTools, and
register them in the catalog under category 'latin'."""
import hashlib
import io
import json
import sys
import urllib.request
from pathlib import Path

from fontTools.ttLib import TTFont

import yaml

ROOT = Path("/home/z/my-project/persian-graphic-designer")
CAT = ROOT / "resources/fonts/catalog/fonts.yaml"
OPEN = ROOT / "resources/fonts/open/latin"
LIC = ROOT / "resources/fonts/licenses"
UA = {"User-Agent": "persian-graphic-designer/0.1"}

# family_id -> (display, gf_dir, [files])  — filenames verified against ofl tree
FAMS = {
    "inter": ("Inter", "inter", ["Inter[opsz,wght].ttf", "Inter-Italic[opsz,wght].ttf"]),
    "montserrat": ("Montserrat", "montserrat", ["Montserrat[wght].ttf", "Montserrat-Italic[wght].ttf"]),
    "dm-sans": ("DM Sans", "dmsans", ["DMSans[opsz,wght].ttf", "DMSans-Italic[opsz,wght].ttf"]),
    "space-grotesk": ("Space Grotesk", "spacegrotesk", ["SpaceGrotesk[wght].ttf"]),
    "archivo": ("Archivo", "archivo", ["Archivo[wdth,wght].ttf", "Archivo-Italic[wdth,wght].ttf"]),
    "oswald": ("Oswald", "oswald", ["Oswald[wght].ttf"]),
    "bebas-neue": ("Bebas Neue", "bebasneue", ["BebasNeue-Regular.ttf"]),
    "playfair-display": ("Playfair Display", "playfairdisplay", ["PlayfairDisplay[wght].ttf", "PlayfairDisplay-Italic[wght].ttf"]),
    "lora": ("Lora", "lora", ["Lora[wght].ttf", "Lora-Italic[wght].ttf"]),
    "ibm-plex-mono": ("IBM Plex Mono", "ibmplexmono", ["IBMPlexMono-Regular.ttf", "IBMPlexMono-Medium.ttf", "IBMPlexMono-SemiBold.ttf", "IBMPlexMono-Bold.ttf"]),
    "roboto": ("Roboto", "roboto", ["Roboto[wdth,wght].ttf", "Roboto-Italic[wdth,wght].ttf"]),
    "manrope": ("Manrope", "manrope", ["Manrope[wght].ttf"]),
}

USAGE = ["latin-companion", "headlines", "body"]


def fetch(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=90) as r:
        return r.read()


def inspect(blob):
    try:
        ft = TTFont(io.BytesIO(blob), fontNumber=0, lazy=True)
        n = ft["name"]
        cmap = ft.getBestCmap()
        latin_ok = all(ord(c) in cmap for c in "AaGgRr19")
        axes = [{"tag": a.axisTag, "min": a.minValue, "max": a.maxValue}
                for a in ft["fvar"].axes] if "fvar" in ft else []
        out = {"family": n.getDebugName(16) or n.getDebugName(1),
               "weight_class": ft["OS/2"].usWeightClass,
               "glyph_count": ft["maxp"].numGlyphs, "axes": axes, "latin_ok": latin_ok}
        ft.close()
        return out
    except Exception:
        return None


def main() -> int:
    catalog = yaml.safe_load(open(CAT))
    OPEN.mkdir(parents=True, exist_ok=True)
    got = 0
    for fid, (disp, gdir, files) in FAMS.items():
        dest = OPEN / fid
        dest.mkdir(parents=True, exist_ok=True)
        entries = []
        for fname in files:
            url = f"https://raw.githubusercontent.com/google/fonts/main/ofl/{gdir}/{fname.replace(' ', '%20').replace('[', '%5B').replace(']', '%5D').replace(',', '%2C')}"
            try:
                blob = fetch(url)
                info = inspect(blob)
                if not info:
                    print(f"  ! invalid: {fname}")
                    continue
                (dest / fname).write_bytes(blob)
                entries.append({"file": f"latin/{fid}/{fname}",
                                "sha256": hashlib.sha256(blob).hexdigest(),
                                "size": len(blob), **info})
                print(f"  + {fid}/{fname} ({info['glyph_count']} glyphs)")
            except Exception as ex:
                print(f"  ! {fname}: {ex}")
        if not entries:
            print(f"  ! FAILED family {fid}")
            continue
        e0 = entries[0]
        entry = {
            "id": fid, "family_display": disp, "family_name": e0["family"],
            "category": "latin", "bundled": True, "downloaded": True,
            "license": "OFL-1.1",
            "license_status": "OPEN_REDISTRIBUTABLE (SIL OFL 1.1, google/fonts ofl/)",
            "source": f"https://github.com/google/fonts/tree/main/ofl/{gdir}",
            "files": entries, "files_count": len(entries),
            "weights": sorted({e["weight_class"] for e in entries}),
            "variable": any(e["axes"] for e in entries), "axes": e0["axes"],
            "usage": USAGE, "language_support": ["en"],
            "persian_complete": False, "persian_coverage_warning": True,
            "note": "Latin companion family — never use as the primary face for Persian text.",
        }
        existing = next((e for e in catalog if e["id"] == fid), None)
        if existing:
            existing.update(entry)
        else:
            catalog.append(entry)
        got += 1
    # license text once for all
    ofl_path = LIC / "_latin-all"
    ofl_path.mkdir(parents=True, exist_ok=True)
    if not any(ofl_path.iterdir()):
        (ofl_path / "OFL-1.1.txt").write_bytes(
            fetch("https://raw.githubusercontent.com/spdx/license-list-data/main/text/OFL-1.1.txt"))
    yaml_text = yaml.safe_dump(catalog, allow_unicode=True, sort_keys=False, width=120)
    CAT.write_text(yaml_text)
    print(f"done: {got}/12 latin families registered")
    return 0


if __name__ == "__main__":
    sys.exit(main())
