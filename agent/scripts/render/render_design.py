#!/usr/bin/env python3
"""render_design.py — Render an HTML design to PNG (and optional PDF) with
Playwright/Chromium. Waits for fonts + images + layout stabilization.

Usage:
  python3 scripts/render/render_design.py design.html --out design.png
      [--pdf design.pdf] [--scale 2] [--size 1080x1350] [--transparent] [--wait 400]
"""
import argparse
import re
import sys
from pathlib import Path

from pathlib import Path as _P


def _repo_root() -> _P:
    for _p in _P(__file__).resolve().parents:
        if (_p / "resources" / "fonts").is_dir():
            return _p
    raise RuntimeError("repo root (resources/fonts) not found")


ROOT = _repo_root()
def parse_size(size: str):
    w, h = size.lower().split("x")
    return int(w), int(h)


def detect_size(html_text: str) -> tuple[int, int] | None:
    m = re.search(r'data-size["\']?\s*[:=]\s*["\']?(\d+)\s*[x×]\s*(\d+)', html_text)
    if m:
        return int(m.group(1)), int(m.group(2))
    m = re.search(r'width:\s*(\d+)px.*?height:\s*(\d+)px', html_text, re.S)
    if m and int(m.group(1)) >= 200 and int(m.group(2)) >= 200:
        return int(m.group(1)), int(m.group(2))
    return None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("html")
    ap.add_argument("--out", required=True)
    ap.add_argument("--pdf")
    ap.add_argument("--scale", type=float, default=1.0)
    ap.add_argument("--size")
    ap.add_argument("--transparent", action="store_true")
    ap.add_argument("--wait", type=int, default=400, help="extra ms after load")
    args = ap.parse_args()

    html_path = Path(args.html).resolve()
    if not html_path.exists():
        print(f"error: {html_path} not found", file=sys.stderr)
        return 2
    html_text = html_path.read_text(encoding="utf-8")

    size = parse_size(args.size) if args.size else detect_size(html_text)
    if not size:
        print("error: no size; pass --size WxH or set html/body dimensions", file=sys.stderr)
        return 2
    w, h = size

    from playwright.sync_api import sync_playwright
    url = html_path.as_uri()
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(
            viewport={"width": w, "height": h},
            device_scale_factor=args.scale,
        )
        page.goto(url, wait_until="networkidle")
        page.evaluate("document.fonts.ready.then(() => true)")
        page.wait_for_function("document.fonts.status === 'loaded'", timeout=15000)
        page.wait_for_timeout(args.wait)  # layout stabilization
        if args.pdf:
            page.pdf(path=str(args.pdf), width=f"{w}px", height=f"{h}px",
                     print_background=True, page_ranges="1")
        page.screenshot(path=str(out), omit_background=args.transparent)
        # report font loading status for QA
        loaded = page.evaluate("""() => Array.from(document.fonts)
            .filter(f => f.status === 'loaded').map(f => f.family)""")
        missing_glyphs = page.evaluate("""() => {
            const probe = ['پ','چ','ژ','گ','ک','ی','آ','،','؟'];
            return probe.filter(ch => ![...document.fonts].some(f => f.status==='loaded'));
        }""")
        browser.close()

    print(f"rendered {out} at {w}x{h} (scale {args.scale})"
          + (f" + pdf {args.pdf}" if args.pdf else ""))
    fonts_used = sorted(set(loaded))
    if fonts_used:
        print(f"fonts loaded: {', '.join(fonts_used)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
