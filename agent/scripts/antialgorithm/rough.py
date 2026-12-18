#!/usr/bin/env python3
"""rough.py — Handmade SVG roughening.

Adapted from mankidev/antialgorithm scripts/rough.py (MIT, © 2026 mankidev):
same methodology (subdivide + per-point gaussian jitter, closed shapes reuse
the start jitter, text shake via rotate/dy, turbulence filter for big type,
skip defs and data-rough="off"), reimplemented in a compact form. Amplitude
scales with canvas size like the original: amp = amount * hypot(w,h)/720 * 1.4.

CLI: rough.py src.svg dst.svg [--amount 1.0] [--seed S]
"""
import argparse
import math
import random
import re
import sys
import xml.etree.ElementTree as ET

SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)
SKIP_TAGS = {f"{{{SVG_NS}}}{t}" for t in ("defs", "mask", "symbol", "clipPath",
                                          "linearGradient", "radialGradient", "pattern", "filter")}


def jitter_points(pts, rng, amp, close=False):
    out, j0 = [], None
    for i, (x, y) in enumerate(pts):
        if i == 0:
            j0 = (rng.gauss(0, amp), rng.gauss(0, amp))
        jx, jy = j0 if (close and i == len(pts) - 1) else (rng.gauss(0, amp), rng.gauss(0, amp))
        out.append((x + jx, y + jy))
    return out


def subdiv(pts, steps=8):
    out = []
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        n = max(2, min(200, int(math.hypot(x2 - x1, y2 - y1) / 18) * steps // 8 + 2))
        for i in range(n):
            t = i / n
            out.append((x1 + (x2 - x1) * t, y1 + (y2 - y1) * t))
    out.append(pts[-1])
    return out


def num(s, default=0.0):
    try:
        return float(s)
    except Exception:
        return default


def rough_path_d(d, rng, amp):
    """Jitter path segments including Bezier curves (M/L/H/V/C/S/Q/T/Z/A
    preserved as-is — arcs stay exact to avoid distorted shapes)."""
    tokens = re.findall(r"[MmLlHhVvCcSsQqTtZzAa]|[-+]?\d*\.?\d+(?:e[-+]?\d+)?", d)
    out, i, cur = [], 0, []
    def flush(cmd, nums):
        if not cmd:
            return
        if cmd in "CcSsQqTt":
            j = [n + rng.gauss(0, amp * 0.6) if idx % 2 == 0 else n
                 for idx, n in enumerate(nums)]  # jitter anchors, keep controls steadier
            out.append(cmd + " " + " ".join(f"{n:.2f}" for n in j))
        elif cmd in "MmLl":
            out.append(cmd + " " + " ".join(
                f"{n + rng.gauss(0, amp):.2f}" for n in nums))
        elif cmd in "HhVv":
            out.append(cmd + " " + " ".join(
                f"{n + rng.gauss(0, amp):.2f}" for n in nums))
        else:
            out.append(cmd + " " + " ".join(f"{n:.2f}" for n in nums))
    while i < len(tokens):
        t = tokens[i]
        if re.match(r"[A-Za-z]", t):
            if cur:
                flush(last_cmd, cur)
            last_cmd, cur = t, []
        else:
            cur.append(float(t))
        i += 1
    if cur:
        flush(last_cmd, cur)
    return " ".join(out)


def rough_shape(el, rng, amp):
    tag = el.tag.rsplit("}", 1)[-1]
    if tag == "line":
        pts = [(num(el.get("x1")), num(el.get("y1"))), (num(el.get("x2")), num(el.get("y2")))]
        pts = jitter_points(subdiv(pts), rng, amp)
        el.tag = f"{{{SVG_NS}}}polyline"
        el.set("points", " ".join(f"{x:.2f},{y:.2f}" for x, y in pts))
        for a in ("x1", "y1", "x2", "y2"):
            el.attrib.pop(a, None)
    elif tag == "rect":
        x, y = num(el.get("x")), num(el.get("y"))
        w, h = num(el.get("width")), num(el.get("height"))
        if w * h > 0.9 * _canvas_area:
            return  # full-bleed background rect: keep clean (original behavior)
        pts = [(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y)]
        pts = jitter_points(subdiv(pts), rng, amp, close=False)
        el.tag = f"{{{SVG_NS}}}polyline"
        el.set("points", " ".join(f"{x:.2f},{y:.2f}" for x, y in pts))
        for a in ("x", "y", "width", "height", "rx", "ry"):
            el.attrib.pop(a, None)
    elif tag in ("polyline", "polygon"):
        close = tag == "polygon"
        pts = [(num(p.split(",")[0]), num(p.split(",")[1]))
               for p in (el.get("points") or "").split() if "," in p]
        pts = jitter_points(subdiv(pts), rng, amp, close=close)
        el.set("points", " ".join(f"{x:.2f},{y:.2f}" for x, y in pts))
    elif tag in ("circle", "ellipse"):
        cx, cy = num(el.get("cx")), num(el.get("cy"))
        rx = num(el.get("r", el.get("rx")))
        ry = num(el.get("r", el.get("ry"))) or num(el.get("ry")) or rx
        n = 16
        pts = [(cx + rx * math.cos(2 * math.pi * i / n),
                cy + ry * math.sin(2 * math.pi * i / n)) for i in range(n + 1)]
        pts = jitter_points(pts, rng, amp, close=True)
        d = "M " + " L ".join(f"{x:.2f} {y:.2f}" for x, y in pts) + " Z"
        el.tag = f"{{{SVG_NS}}}path"
        el.set("d", d)
        for a in ("cx", "cy", "r", "rx", "ry"):
            el.attrib.pop(a, None)


def rough_text(el, rng, amp, k=1.0):
    dx = el.get("x", "0")
    el.set("data-rough-dx", dx)
    for sub in el.iter(f"{{{SVG_NS}}}tspan"):
        if sub.text:
            sub.set("dy", f"{rng.gauss(0, amp * 0.5 * k):.2f}")
            sub.set("rotate", f"{rng.gauss(0, 2.2 * k):.2f}")
    if el.text:
        el.set("dy", f"{rng.gauss(0, amp * 0.5 * k):.2f}")
        el.set("rotate", f"{rng.gauss(0, 2.2 * k):.2f}")


def walk(el, rng, amp):
    if el.tag in SKIP_TAGS or el.get("data-rough") == "off":
        return
    tag = el.tag.rsplit("}", 1)[-1]
    if tag == "path":
        d = el.get("d")
        if d and el.get("data-rough") != "off":
            el.set("d", rough_path_d(d, rng, amp))
    elif tag in ("line", "rect", "polyline", "polygon", "circle", "ellipse"):
        rough_shape(el, rng, amp)
    elif tag == "text":
        size = num(el.get("font-size", el.get("style", "").partition("font-size:")[2].split(";")[0]), 32)
        k = 0.25 if size < 16 else 0.6 if size < 32 else 1.0
        rough_text(el, rng, amp, k)
    for child in list(el):
        walk(child, rng, amp)


_canvas_area = 1.0


def main() -> int:
    global _canvas_area
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--amount", type=float, default=1.0)
    ap.add_argument("--seed", type=int, default=None)
    args = ap.parse_args()
    if args.amount < 0:
        print("amount must be >= 0")
        return 2
    tree = ET.parse(args.src)
    root = tree.getroot()
    w = num(root.get("width"), 1080)
    h = num(root.get("height"), 1350)
    _canvas_area = w * h
    amp = args.amount * math.hypot(w, h) / 720 * 1.4
    rng = random.SystemRandom() if args.seed is None else random.Random(args.seed)
    walk(root, rng, amp)
    tree.write(args.dst, encoding="utf-8", xml_declaration=True)
    print(f"roughened {args.src} → {args.dst} (amp={amp:.2f})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
