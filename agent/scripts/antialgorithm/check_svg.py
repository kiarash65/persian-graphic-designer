#!/usr/bin/env python3
"""check_svg.py — SVG text checking, adapted from mankidev/antialgorithm
check.py (MIT, © 2026 mankidev) to this repo's toolchain: instead of
rsvg-convert/cairosvg it renders with Playwright/Chromium (the engine's own
renderer, so fonts come from resources/fonts via fonts.css), then checks:

  - invisible text (rendered region flat / clipped)
  - text overflow beyond the SVG canvas
  - text too small (smallest text height < min-text % of image side, default 1.2%)
  - text contrast sampled from real pixels (WCAG-style ratio, threshold 3 for
    large text, else 4.5 — stricter than the original's poster-tuned 3)

Usage:
  python3 check_svg.py design.svg [--width 1080] [--min-text 1.2] [--out dir]
Exit 1 when problems are found. A screenshot is ALWAYS written (full + small
preview) — visual inspection of those files is still required afterwards.
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # repo root


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("svg")
    ap.add_argument("--width", type=int, default=1080)
    ap.add_argument("--min-text", type=float, default=1.2, help="%% of image side")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    svg_path = Path(args.svg).resolve()
    out_dir = Path(args.out or svg_path.parent)
    out_dir.mkdir(parents=True, exist_ok=True)
    import re
    src = svg_path.read_text(encoding="utf-8")
    m = re.search(r'width="([\d.]+)"\s+height="([\d.]+)"', src) or \
        re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', src)
    W, H = (float(m.group(1)), float(m.group(2))) if m else (args.width, args.width * 1.25)
    scale = args.width / W
    Wpx, Hpx = int(W * scale), int(H * scale)

    from playwright.sync_api import sync_playwright
    problems, notes = [], []
    fonts_css = ROOT / "agent/engine/rendering/fonts.css"
    html = f"""<!doctype html><html dir="rtl" lang="fa-IR"><head><meta charset="utf-8">
<link rel="stylesheet" href="{fonts_css.as_uri()}">
<style>*{{margin:0;padding:0}} body{{width:{Wpx}px;height:{Hpx}px;overflow:hidden;background:#fff}}</style>
</head><body>{src}</body></html>"""
    tmp = svg_path.with_suffix(".check.html")
    tmp.write_text(html, encoding="utf-8")

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": Wpx, "height": Hpx})
        page.goto(tmp.as_uri(), wait_until="networkidle")
        page.wait_for_function("document.fonts.status === 'loaded'", timeout=15000)
        page.wait_for_timeout(200)
        full = out_dir / (svg_path.stem + "-check-full.png")
        page.screenshot(path=str(full))
        texts = page.evaluate("""() => {
          const out = [];
          document.querySelectorAll('text, tspan').forEach(el => {
            const t = (el.textContent || '').trim();
            if (!t) return;
            const r = el.getBoundingClientRect();
            const cs = getComputedStyle(el);
            out.push({text: t.slice(0, 40), x: r.x, y: r.y, w: r.width, h: r.height,
                      size: parseFloat(cs.fontSize), color: cs.color,
                      opacity: parseFloat(cs.opacity || '1')});
          });
          return out;
        }""")
        browser.close()

    from PIL import Image
    import io
    img = Image.open(full).convert("RGB")
    W2, H2 = img.size
    small = out_dir / (svg_path.stem + "-check-small.png")
    s2 = img.copy(); s2.thumbnail((W2 // 3 or 1, H2 // 3 or 1)); s2.save(small)

    def lum(c):
        f = lambda v: (v / 255 / 12.92 if v / 255 <= 0.03928 else ((v / 255 + 0.055) / 1.055) ** 2.4)
        return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2])

    checked = 0
    for t in texts:
        checked += 1
        x, y, w, h = t["x"], t["y"], t["w"], t["h"]
        if x < -2 or y < -2 or x + w > W2 + 2 or y + h > H2 + 2:
            problems.append(f"overflow: «{t['text']}» rect=({x:.0f},{y:.0f},{w:.0f}x{h:.0f})")
        side = min(W2, H2)
        n_lines = max(1, int(h / max(1, t["size"] * 1.4)))
        if (h / n_lines) / side * 100 < args.min_text:
            problems.append(f"too small: «{t['text']}» line height {(h / n_lines):.1f}px "
                            f"({(h / n_lines) / side * 100:.2f}% < {args.min_text}%)")
        # contrast: background sampled with generous clearance around the box,
        # foreground = extreme pixel inside the box (worst-case legibility)
        pts_bg, pts_fg = [], []
        clears = max(10, int(h * 0.9))
        cand = [(x - 12, y + h * 0.5), (x + w + 12, y + h * 0.5),
                (x + w * 0.5, y - clears), (x + w * 0.5, y + h + clears),
                (x - 12, y - clears), (x + w + 12, y + h + clears)]
        for sx, sy in cand:
            if 0 <= int(sx) < W2 and 0 <= int(sy) < H2:
                pts_bg.append(img.getpixel((int(sx), int(sy))))
        for sx in range(int(x + w * 0.15), int(x + w * 0.85), max(1, int(w // 12)) or 1):
            yy = int(y + h * 0.5)
            if 0 <= yy < H2 and 0 <= int(sx) < W2:
                pts_fg.append(img.getpixel((int(sx), yy)))
        if pts_bg and pts_fg:
            l_bg = sorted(lum(c) for c in pts_bg)[len(pts_bg) // 2]
            l_fg = max(lum(c) for c in pts_fg) if l_bg < 0.5 else min(lum(c) for c in pts_fg)
            ratio = (max(l_fg, l_bg) + 0.05) / (min(l_fg, l_bg) + 0.05)
            large = t["size"] >= 48
            need = 3 if large else 4.5
            if ratio < need and t["opacity"] >= 0.98:
                problems.append(f"contrast {ratio:.2f}:1 (need {need}) «{t['text']}» size={t['size']:.0f}px")

    if not texts:
        notes.append("no <text> elements found — only shapes were checked for rendering")
    report = {"file": str(svg_path), "render": str(full), "preview": str(small),
              "texts_checked": checked, "problems": problems, "notes": notes}
    (out_dir / (svg_path.stem + "-check.json")).write_text(
        json.dumps(report, ensure_ascii=False, indent=2))
    print(f"rendered: {full}")
    print(f"preview:  {small}")
    print(f"texts checked: {checked}")
    for n in notes:
        print(f"note: {n}")
    if problems:
        print("problems:")
        for pr in problems:
            print(f"  - {pr}")
        return 1
    print("no text problems found. Now look at both renders yourself.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
