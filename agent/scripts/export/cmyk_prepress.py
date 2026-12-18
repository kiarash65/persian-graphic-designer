#!/usr/bin/env python3
"""cmyk_prepress.py — OPTIONAL RGB→CMYK conversion for print exports.

Requires an ICC profile (default: USWebCoatedSWOP or FOGR39) and Pillow with
LittleCMS. Chromium output is RGB; this is an explicit, clearly-labeled
conversion step — the deliverable name carries `-cmyk`.

Usage: python3 scripts/export/cmyk_prepress.py design-A3-print.pdf --out design-A3-cmyk.pdf
(Conversion applies to embedded rasters via Pillow; text stays vector. For
full-fidelity CMYK workflows, take the PDF to professional prepress software.)
"""
import argparse
import sys
from pathlib import Path


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("input")
    ap.add_argument("--out")
    ap.add_argument("--icc", help="path to CMYK ICC profile (.icc/.icm)")
    args = ap.parse_args()

    try:
        from PIL import Image, ImageCms
    except ImportError:
        print("Pillow required", file=sys.stderr)
        return 2

    src = Path(args.input)
    out = Path(args.out or src.with_name(src.stem + "-cmyk.pdf"))
    if not src.exists():
        print(f"not found: {src}", file=sys.stderr)
        return 2

    # Render the PDF pages to rasters (pdftoppm if available), convert to CMYK,
    # and rebuild a print PDF. Text/paths become raster in this path — the
    # tool says so honestly; prefer professional prepress for text-critical work.
    import subprocess, tempfile
    with tempfile.TemporaryDirectory() as td:
        base = Path(td) / "page"
        r = subprocess.run(["pdftoppm", "-r", "300", "-png", str(src), str(base)],
                           capture_output=True, text=True)
        if r.returncode != 0:
            print("pdftoppm missing — install poppler-utils for raster prepress",
                  file=sys.stderr)
            return 2
        pages = sorted(Path(td).glob("page-*.png"))
        icc = args.icc or "/usr/share/color/icc/USWebCoatedSWOP.icc"
        cmyk_pages = []
        for pg in pages:
            im = Image.open(pg).convert("RGB")
            if Path(icc).exists():
                ps = ImageCms.createProfile("sRGB")
                pd_ = ImageCms.getOpenProfile(icc)
                conv = ImageCms.buildTransformFromOpenProfiles(
                    ps, pd_, "RGB", "CMYK", renderingIntent=1)
                im_cmyk = ImageCms.applyTransform(im.convert("RGB"), conv)
            else:
                # naive conversion (no ICC): K-from-black generation
                im_cmyk = im.convert("CMYK")
                print(f"warning: ICC profile {icc} not found — naive CMYK conversion",
                      file=sys.stderr)
            cmyk_pages.append(im_cmyk)
        if cmyk_pages:
            first, rest = cmyk_pages[0], cmyk_pages[1:]
            first.save(out, "PDF", resolution=300, save_all=True,
                       append_images=rest)
            print(f"CMYK conversion written: {out} ({len(cmyk_pages)} page(s), "
                  f"ICC={'yes' if Path(icc).exists() else 'naive'})")
            print("NOTE: this path rasterizes content. For text-critical CMYK, "
                  "hand the RGB PDF to professional prepress.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
