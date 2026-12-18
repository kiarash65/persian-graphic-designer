#!/usr/bin/env python3
"""raster_edit.py — The agent's direct raster editing tool (Pillow).

Operations: crop, resize, rotate, flip, brightness, contrast, saturation,
grayscale, invert, blur, sharpen, sepia, opacity-composite onto background,
round-corners mask, border. Chains in one call:

  python3 raster_edit.py in.png out.png --resize 1080,1350 \
      --crop 100,100,800,1000 --brightness 1.1 --contrast 1.05 \
      --saturation 0.9 --rotate 3 --flip h --grayscale --border 20,FFE8C4 --round 40

Every op is applied in the order listed here. Print summary of applied ops.
"""
import argparse
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps


def sepia(im):
    im = im.convert("RGB")
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b = px[x, y]
            px[x, y] = (min(255, int(r * 0.393 + g * 0.769 + b * 0.189)),
                        min(255, int(r * 0.349 + g * 0.686 + b * 0.168)),
                        min(255, int(r * 0.272 + g * 0.534 + b * 0.131)))
    return im


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("input")
    ap.add_argument("output")
    ap.add_argument("--crop", help="l,t,r,b")
    ap.add_argument("--resize", help="w,h (one negative keeps aspect)")
    ap.add_argument("--rotate", type=float)
    ap.add_argument("--flip", choices=["h", "v"])
    ap.add_argument("--brightness", type=float, default=1.0)
    ap.add_argument("--contrast", type=float, default=1.0)
    ap.add_argument("--saturation", type=float, default=1.0)
    ap.add_argument("--sharpness", type=float, default=1.0)
    ap.add_argument("--blur", type=float, default=0)
    ap.add_argument("--grayscale", action="store_true")
    ap.add_argument("--invert", action="store_true")
    ap.add_argument("--sepia", action="store_true")
    ap.add_argument("--border", help="width,color")
    ap.add_argument("--round", type=int, help="corner radius")
    args = ap.parse_args()

    im = Image.open(args.input).convert("RGBA")
    ops = []
    if args.crop:
        l, t, r, b = [int(v) for v in args.crop.split(",")]
        im = im.crop((l, t, r, b)); ops.append(f"crop({args.crop})")
    if args.resize:
        w, h = [int(v) for v in args.resize.split(",")]
        if w < 0: w = int(im.width * h / im.height)
        if h < 0: h = int(im.height * w / im.width)
        im = im.resize((w, h), Image.LANCZOS); ops.append(f"resize({w}x{h})")
    if args.rotate:
        im = im.rotate(args.rotate, expand=True, resample=Image.BICUBIC); ops.append(f"rotate({args.rotate})")
    if args.flip:
        im = im.transpose(Image.FLIP_LEFT_RIGHT if args.flip == "h" else Image.FLIP_TOP_BOTTOM)
        ops.append(f"flip({args.flip})")
    if args.brightness != 1.0:
        im = ImageEnhance.Brightness(im).enhance(args.brightness); ops.append(f"brightness({args.brightness})")
    if args.contrast != 1.0:
        im = ImageEnhance.Contrast(im).enhance(args.contrast); ops.append(f"contrast({args.contrast})")
    if args.saturation != 1.0:
        im = ImageEnhance.Color(im).enhance(args.saturation); ops.append(f"saturation({args.saturation})")
    if args.sharpness != 1.0:
        im = ImageEnhance.Sharpness(im).enhance(args.sharpness); ops.append(f"sharpness({args.sharpness})")
    if args.blur:
        im = im.filter(ImageFilter.GaussianBlur(args.blur)); ops.append(f"blur({args.blur})")
    if args.grayscale:
        im = ImageOps.grayscale(im).convert("RGBA"); ops.append("grayscale")
    if args.invert:
        im = ImageOps.invert(im.convert("RGB")).convert("RGBA"); ops.append("invert")
    if args.sepia:
        im = sepia(im).convert("RGBA"); ops.append("sepia")
    if args.round:
        mask = Image.new("L", im.size, 0)
        d = ImageDraw.Draw(mask)
        d.rounded_rectangle([0, 0, im.width - 1, im.height - 1], args.round, fill=255)
        im.putalpha(mask); ops.append(f"round({args.round})")
    if args.border:
        bw, color = args.border.split(",")
        bw = int(bw)
        im = ImageOps.expand(im.convert("RGB"), border=bw, fill=color).convert("RGBA")
        ops.append(f"border({bw},{color})")

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    fmt = out.suffix.lower().lstrip(".")
    save_kw = {"quality": 92, "dpi": (300, 300)} if fmt in ("jpg", "jpeg") else {}
    im.convert("RGB" if fmt in ("jpg", "jpeg") else "RGBA").save(out, **save_kw)
    print(f"saved {out} ({im.width}x{im.height}) ops: {'; '.join(ops) or 'none'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
