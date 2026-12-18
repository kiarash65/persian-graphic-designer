#!/usr/bin/env python3
"""export_design.py — Export a design to multiple formats.

  PNG (1x/2x/4x), transparent PNG, PDF (screen or exact print size),
  social-size variants.

Usage:
  python3 scripts/render/export_design.py design.html --out exports/ \
      [--formats png,png2x,pdf,transparent] [--print A3] [--size 1080x1350]
"""
import argparse
import sys
from pathlib import Path

from pathlib import Path as _P


def _repo_root() -> _P:
    for _p in _P(__file__).resolve().parents:
        if (_p / "resources" / "fonts").is_dir():
            return _p
    raise RuntimeError("repo root (resources/fonts) not found")


ROOT = _repo_root()
sys.path.insert(0, str(ROOT / "agent/scripts" / "render"))

PRINT_MM = {"A4": (210, 297), "A3": (297, 420), "A2": (420, 594),
            "A1": (594, 841), "A0": (841, 1189)}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("html")
    ap.add_argument("--out", default="exports")
    ap.add_argument("--formats", default="png,png2x,pdf")
    ap.add_argument("--size")
    ap.add_argument("--print", dest="print_size")
    ap.add_argument("--bleed-mm", type=float, default=3.0)
    args = ap.parse_args()

    from playwright.sync_api import sync_playwright
    from render_design import detect_size, parse_size

    html_path = Path(args.html).resolve()
    outdir = Path(args.out); outdir.mkdir(parents=True, exist_ok=True)
    stem = html_path.stem
    size = parse_size(args.size) if args.size else detect_size(html_path.read_text(encoding="utf-8"))
    if not size:
        print("error: unknown size — pass --size", file=sys.stderr)
        return 2
    w, h = size
    formats = [f.strip() for f in args.formats.split(",")]

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": w, "height": h})
        page.goto(html_path.as_uri(), wait_until="networkidle")
        page.wait_for_function("document.fonts.status === 'loaded'", timeout=15000)
        page.wait_for_timeout(300)

        made = []
        if "png" in formats:
            f = outdir / f"{stem}.png"; page.screenshot(path=str(f)); made.append(f)
        if "png2x" in formats:
            page.set_viewport_size({"width": w, "height": h})
            f = outdir / f"{stem}@2x.png"
            page.screenshot(path=str(f), device_scale_factor=2, clip={"x": 0, "y": 0, "width": w, "height": h})
            made.append(f)
        if "transparent" in formats:
            f = outdir / f"{stem}-transparent.png"
            page.screenshot(path=str(f), omit_background=True); made.append(f)
        if "pdf" in formats:
            f = outdir / f"{stem}.pdf"
            page.pdf(path=str(f), width=f"{w}px", height=f"{h}px", print_background=True, page_ranges="1")
            made.append(f)
        if args.print_size:
            key = args.print_size.upper()
            tw, th = PRINT_MM[key]
            bleed = args.bleed_mm
            full_w_mm, full_h_mm = tw + 2 * bleed, th + 2 * bleed
            # render the html at mm-proportional px (300dpi)
            px_w = int(full_w_mm / 25.4 * 300)
            px_h = int(full_h_mm / 25.4 * 300)
            page.set_viewport_size({"width": px_w, "height": px_h})
            page.wait_for_timeout(300)
            f = outdir / f"{stem}-{key}-print.pdf"
            page.pdf(path=str(f), width=f"{full_w_mm}mm", height=f"{full_h_mm}mm",
                     print_background=True, page_ranges="1")
            made.append(f)
            f2 = outdir / f"{stem}-{key}-preview.png"
            page.screenshot(path=str(f2))
            made.append(f2)
            print(f"print export: {key} trim {tw}x{th}mm + {bleed}mm bleed → PDF {full_w_mm}x{full_h_mm}mm "
                  f"(RGB — run cmyk_prepress.py for CMYK)")
        browser.close()

    for f in made:
        print(f"exported {f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
