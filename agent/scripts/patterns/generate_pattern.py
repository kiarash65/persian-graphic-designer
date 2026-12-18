#!/usr/bin/env python3
"""generate_pattern.py — Procedural SVG pattern/shape generator (shared, non-AI).

Types: topographic | mandala | rosette | spirograph | guilloche | blobs |
       waves | halftone | grid | tessellation | lattice | woven | stars

All output is editable SVG (pure shapes, no filters). Parameters are embedded
as data-* attributes so a pattern can be reproduced exactly:
  data-pattern='{"type":..., "seed":..., ...}'

CLI: python3 generate_pattern.py --type mandala --seed 7 --size 1000 --out p.svg
     [--density 0.5] [--scale 1.0] [--rotation 0] [--spacing 20] [--complexity 6]
     [--color "#1B4D3E"] [--accent "#E8C46B"] [--stroke-width 2] [--opacity 1.0]
     [--fill none]
"""
import argparse
import json
from pathlib import Path
import math
import random
import sys


def lerp(a, b, t):
    return a + (b - a) * t


def gen_topographic(rng, S, density, spacing, color, sw, opacity, accent):
    """Nested distorted closed curves — contour-map feel."""
    out, rings = [], int(6 + density * 14)
    cx, cy = S * 0.5, S * 0.5
    for r in range(rings):
        rad = spacing * (r + 1)
        pts = []
        n = 40 + r * 4
        wob = rng.uniform(0.15, 0.5)
        for i in range(n):
            a = 2 * math.pi * i / n
            rr = rad * (1 + wob * math.sin(a * rng.randint(2, 5) + r) +
                        rng.uniform(-0.08, 0.08))
            pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
        d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"
        out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}" opacity="{opacity:.2f}"/>')
        if r == rings // 2 and accent != color:
            out.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{rad * 0.16:.0f}" fill="{accent}" opacity="{opacity:.2f}"/>')
    return out


def gen_mandala(rng, S, density, complexity, color, accent, sw, opacity):
    cx = cy = S / 2
    petals = int(8 + density * 24)
    layers = int(3 + complexity)
    out = [f'<circle cx="{cx}" cy="{cy}" r="{S*0.44:.0f}" fill="none" stroke="{color}" stroke-width="{sw}"/>']
    for L in range(layers):
        r = S * 0.42 * (L + 1) / layers
        for i in range(petals):
            a = 2 * math.pi * i / petals + L * math.pi / petals
            x, y = cx + r * math.cos(a), cy + r * math.sin(a)
            c = accent if (i + L) % 2 else color
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{max(3, S*0.02*(1-0.6*L/layers)):.1f}" '
                       f'fill="{c}" opacity="{opacity:.2f}"/>')
    for i in range(petals):
        a = 2 * math.pi * i / petals
        out.append(f'<line x1="{cx:.0f}" y1="{cy:.0f}" x2="{cx + S*0.44*math.cos(a):.1f}" '
                   f'y2="{cy + S*0.44*math.sin(a):.1f}" stroke="{color}" stroke-width="{sw}" opacity="{opacity*0.6:.2f}"/>')
    return out


def gen_rosette(rng, S, density, complexity, color, sw, opacity):
    """Eight-fold Persian tile rosette (شمسه skeleton)."""
    cx = cy = S / 2
    out = []
    for layer_r in (0.44, 0.33, 0.22):
        pts = []
        for i in range(16):
            a = 2 * math.pi * i / 16
            rr = S * layer_r * (1.0 if i % 2 == 0 else 0.82)
            pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
        d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"
        out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}" opacity="{opacity:.2f}"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{S*0.09:.0f}" fill="{color}" opacity="{opacity:.2f}"/>')
    return out


def gen_spirograph(rng, S, density, complexity, color, sw, opacity, accent):
    out, cx, cy = [], S / 2, S / 2
    R = S * 0.4
    for k in range(int(3 + density * 6)):
        r = R * rng.uniform(0.3, 0.75)
        d_off = rng.uniform(0, r)
        n = 200
        pts = []
        for i in range(n):
            t = 2 * math.pi * i / n * int(1 + complexity)
            x = cx + (R - r) * math.cos(t) + d_off * math.cos((R - r) / r * t)
            y = cy + (R - r) * math.sin(t) - d_off * math.sin((R - r) / r * t)
            pts.append((x, y))
        d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"
        c = accent if k % 3 == 2 else color
        out.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{sw}" opacity="{opacity*0.85:.2f}"/>')
    return out


def gen_guilloche(rng, S, density, color, accent, sw, opacity):
    out, cx, cy = [], S / 2, S / 2
    for k in range(2):
        pts = []
        for i in range(600):
            t = 2 * math.pi * i / 600
            a = S * 0.42
            b = a * (0.4 + 0.25 * k)
            x = cx + a * math.cos(t) + b * math.cos(9 * t + k)
            y = cy + a * math.sin(t) + b * math.sin(9 * t + k)
            pts.append((x, y))
        d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts)
        c = accent if k else color
        out.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{sw}" opacity="{opacity:.2f}"/>')
    return out


def gen_blobs(rng, S, density, color, accent, opacity, fill):
    out = []
    for k in range(int(3 + density * 8)):
        cx, cy = rng.uniform(S * 0.2, S * 0.8), rng.uniform(S * 0.2, S * 0.8)
        r = rng.uniform(S * 0.05, S * 0.16)
        n = 14
        pts = []
        for i in range(n):
            a = 2 * math.pi * i / n
            rr = r * rng.uniform(0.75, 1.25)
            pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
        # smooth closed catmull-rom-ish
        d = "M " + " Q ".join(
            f"{pts[i][0]:.1f} {pts[i][1]:.1f} {(pts[(i+1)%n][0]+pts[i][0])/2:.1f} {(pts[(i+1)%n][1]+pts[i][1])/2:.1f}"
            for i in range(n)) + " Z"
        c = accent if k % 3 == 1 else color
        out.append(f'<path d="{d}" fill="{fill if fill != "none" else c}" '
                   f'stroke="none" opacity="{opacity*0.7:.2f}"/>')
    return out


def gen_waves(rng, S, density, spacing, color, sw, opacity, accent):
    out = []
    rows = int((6 + density * 14))
    for r in range(rows):
        y0 = S * (r + 0.5) / rows
        pts = [(0, y0)]
        for x in range(0, S + 20, 20):
            pts.append((x, y0 + spacing * 0.5 * math.sin(x / spacing + r)))
        d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts)
        c = accent if r % 4 == 2 else color
        out.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{sw}" opacity="{opacity:.2f}"/>')
    return out


def gen_halftone(rng, S, density, color, opacity, fill):
    out, rows = [], int(14 + density * 22)
    for r in range(rows):
        y = S * (r + 0.5) / rows
        n = rows
        for c in range(n):
            x = S * (c + 0.5) / n
            rad = max(0.8, S * 0.012 * (rows - r) * (1 + 0.3 * math.sin(c)))
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rad:.1f}" fill="{color}" opacity="{opacity:.2f}"/>')
    return out


def gen_grid(rng, S, spacing, color, sw, opacity, accent):
    out = []
    for x in range(0, S + 1, spacing):
        out.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{S}" stroke="{color}" stroke-width="{sw}" opacity="{opacity:.2f}"/>')
    for y in range(0, S + 1, spacing):
        out.append(f'<line x1="0" y1="{y}" x2="{S}" y2="{y}" stroke="{color}" stroke-width="{sw}" opacity="{opacity:.2f}"/>')
    return out


def gen_tessellation(rng, S, spacing, color, accent, sw, opacity, fill):
    """Hexagon tiling."""
    out, r = [], spacing / 2
    dx = r * math.sqrt(3)
    row = 0
    y = 0.0
    while y < S + r:
        x = 0.0 if row % 2 == 0 else dx / 2
        while x < S + r:
            pts = [(x + r * math.cos(2 * math.pi * i / 6), y + r * math.sin(2 * math.pi * i / 6))
                   for i in range(6)]
            d = "M " + " L ".join(f"{px:.1f} {py:.1f}" for px, py in pts) + " Z"
            c = accent if (row + int(x / max(1, dx))) % 5 == 0 else color
            out.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{sw}" opacity="{opacity:.2f}"/>')
            x += dx
        y += r * 1.5
        row += 1
    return out


def gen_lattice(rng, S, spacing, color, sw, opacity):
    out = []
    for x in range(0, S + spacing, spacing):
        out.append(f'<line x1="{x}" y1="0" x2="0" y2="{x}" stroke="{color}" stroke-width="{sw}" opacity="{opacity:.2f}"/>')
        out.append(f'<line x1="{S - x}" y1="0" x2="{S}" y2="{x}" stroke="{color}" stroke-width="{sw}" opacity="{opacity:.2f}"/>')
    return out


def gen_woven(rng, S, spacing, color, accent, sw, opacity):
    out = []
    i = 0
    for y in range(0, S, spacing):
        c = accent if i % 2 else color
        out.append(f'<line x1="0" y1="{y}" x2="{S}" y2="{y}" stroke="{c}" stroke-width="{spacing*0.42:.0f}" opacity="{opacity:.25:.2f}"/>')
        i += 1
    i = 0
    for x in range(0, S, spacing):
        c = color if i % 2 else accent
        out.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{S}" stroke="{c}" stroke-width="{spacing*0.42:.0f}" opacity="{opacity:.25:.2f}"/>')
        i += 1
    return out


def gen_stars(rng, S, density, color, accent, opacity, fill):
    out = []
    for k in range(int(10 + density * 50)):
        cx, cy = rng.uniform(0, S), rng.uniform(0, S)
        r = rng.uniform(S * 0.01, S * 0.05)
        pts = []
        for i in range(10):
            a = math.pi * i / 5 - math.pi / 2
            rr = r if i % 2 == 0 else r * 0.42
            pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
        d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"
        c = accent if k % 4 == 1 else color
        out.append(f'<path d="{d}" fill="{c if fill == "none" else fill}" opacity="{opacity:.2f}"/>')
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--type", required=True,
                    choices=["topographic", "mandala", "rosette", "spirograph",
                             "guilloche", "blobs", "waves", "halftone", "grid",
                             "tessellation", "lattice", "woven", "stars"])
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--size", type=int, default=1000)
    ap.add_argument("--density", type=float, default=0.5)
    ap.add_argument("--scale", type=float, default=1.0)
    ap.add_argument("--rotation", type=float, default=0.0)
    ap.add_argument("--spacing", type=float, default=40)
    ap.add_argument("--complexity", type=int, default=5)
    ap.add_argument("--color", default="#1B4D3E")
    ap.add_argument("--accent", default="#E8C46B")
    ap.add_argument("--stroke-width", type=float, default=2)
    ap.add_argument("--opacity", type=float, default=1.0)
    ap.add_argument("--fill", default="none")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    rng = random.Random(args.seed)
    S = args.size
    kw = dict(density=args.density, color=args.color, accent=args.accent,
              sw=args.stroke_width, opacity=args.opacity, fill=args.fill,
              spacing=args.spacing, complexity=args.complexity)
    fn = {
        "topographic": lambda: gen_topographic(rng, S, args.density, args.spacing, args.color, args.stroke_width, args.opacity, args.accent),
        "mandala": lambda: gen_mandala(rng, S, args.density, args.complexity, args.color, args.accent, args.stroke_width, args.opacity),
        "rosette": lambda: gen_rosette(rng, S, args.density, args.complexity, args.color, args.stroke_width, args.opacity),
        "spirograph": lambda: gen_spirograph(rng, S, args.density, args.complexity, args.color, args.accent, args.stroke_width, args.opacity),
        "guilloche": lambda: gen_guilloche(rng, S, args.density, args.color, args.accent, args.stroke_width, args.opacity),
        "blobs": lambda: gen_blobs(rng, S, args.density, args.color, args.accent, args.opacity, args.fill),
        "waves": lambda: gen_waves(rng, S, args.density, args.spacing, args.color, args.stroke_width, args.opacity, args.accent),
        "halftone": lambda: gen_halftone(rng, S, args.density, args.color, args.opacity, args.fill),
        "grid": lambda: gen_grid(rng, S, args.spacing, args.color, args.stroke_width, args.opacity, args.accent),
        "tessellation": lambda: gen_tessellation(rng, S, args.spacing, args.color, args.accent, args.stroke_width, args.opacity, args.fill),
        "lattice": lambda: gen_lattice(rng, S, args.spacing, args.color, args.stroke_width, args.opacity),
        "woven": lambda: gen_woven(rng, S, args.spacing, args.color, args.accent, args.stroke_width, args.opacity),
        "stars": lambda: gen_stars(rng, S, args.density, args.color, args.accent, args.opacity, args.fill),
    }[args.type]

    parts = fn()
    params = {"type": args.type, "seed": args.seed, "size": S, "density": args.density,
              "scale": args.scale, "rotation": args.rotation, "spacing": args.spacing,
              "complexity": args.complexity, "color": args.color, "accent": args.accent,
              "stroke_width": args.stroke_width, "opacity": args.opacity, "fill": args.fill}
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{S}" height="{S}" '
           f'viewBox="0 0 {S} {S}" data-pattern=\'{json.dumps(params)}\'>'
           f'<g transform="rotate({args.rotation} {S/2} {S/2}) scale({args.scale}) '
           f'translate({S*(1-args.scale)/2:.0f} {S*(1-args.scale)/2:.0f})">'
           + "".join(parts) + "</g></svg>")
    Path(args.out).write_text(svg, encoding="utf-8")
    print(f"pattern written: {args.out} ({len(parts)} elements, type={args.type}, seed={args.seed})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
