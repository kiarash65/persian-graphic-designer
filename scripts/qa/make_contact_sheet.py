#!/usr/bin/env python3
"""make_contact_sheet.py — Build a contact sheet (grid of images) for series QA.

  python3 scripts/qa/make_contact_sheet.py <dir-or-files...> --out sheet.jpg [--cols 3] [--label]
"""
import argparse
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SYSTEM_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("inputs", nargs="+")
    ap.add_argument("--out", required=True)
    ap.add_argument("--cols", type=int, default=3)
    ap.add_argument("--cell", type=int, default=420)
    ap.add_argument("--label", action="store_true")
    args = ap.parse_args()

    files = []
    for inp in args.inputs:
        p = Path(inp)
        if p.is_dir():
            files += sorted(p.glob("**/*.png")) + sorted(p.glob("**/*.jpg"))
        else:
            files.append(p)
    if not files:
        print("no images found", file=sys.stderr)
        return 2

    cell = args.cell
    cols = args.cols
    rows = (len(files) + cols - 1) // cols
    label_h = 26 if args.label else 0
    sheet = Image.new("RGB", (cols * cell, rows * (cell + label_h)), (245, 245, 245))
    draw = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype(SYSTEM_SANS, 15)
    except Exception:
        font = ImageFont.load_default()

    for i, f in enumerate(files):
        img = Image.open(f).convert("RGB")
        img.thumbnail((cell - 8, cell - 8))
        x = (i % cols) * cell
        y = (i // cols) * (cell + label_h)
        sheet.paste(img, (x + (cell - img.width) // 2, y + (cell - img.height) // 2))
        if args.label:
            draw.text((x + 8, y + cell + 4), f.name[:44], fill=(40, 40, 40), font=font)
    sheet.save(args.out, quality=88)
    print(f"contact sheet: {args.out} ({len(files)} images, {cols}x{rows})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
