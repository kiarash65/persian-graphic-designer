#!/usr/bin/env python3
"""seed.py — AntiAlgorithm visual/text/idea seeding.

Adapted from mankidev/antialgorithm scripts/seed.py (MIT, © 2026 mankidev),
retuned for Persian graphic design: same methodology (roll axes, avoid the
last-12 repeats, clash detection, FIXED_COLOR methods) with Persian everyday
specifics instead of imported regional clichés.

CLI:
  python3 seed.py visual|text|idea [--only axis] [--keep "axis=value"]... [--no-log]
"""
import argparse
import json
import random
import sys

import history  # noqa: F401  (module-local import)

rng = random.SystemRandom()

METHODS = {
    "hand-and-print": ["riso misregistration", "letterpress bite", "one-stencil silkscreen",
                       "hand-inked brush, few strokes", "rubber-stamp overprint",
                       "photocopier degradation", "linocut with visible gouges"],
    "screen-and-machine": ["LED dot matrix", "terminal monospace grid", "thermal receipt printer",
                           "oscilloscope trace", "CRT scanline shimmer", "plotter pen hatching",
                           "pixel dithering, two tones"],
    "camera-and-science": ["x-ray image", "thermal camera false colors", "microscope field",
                           "long-exposure light streaks", "specimen scan with scale bar",
                           "satellite false-color", "sonar/echo mapping"],
    "material-and-light": ["torn kraft paper, deckle edge", "clay/terracotta relief",
                           "rusted metal stencil", "backlit fabric weave", "water-stained wall",
                           "hard noon shadow geometry", "neon tube through dust"],
}
COLORS = ["single ink on paper", "two inks, no blend", "black + one hot accent",
          "muted lapis + gold", "turquoise + brick", "cream ground, ink type",
          "full-bleed saturated flat", "desaturated with one neon", "the method's own colors"]
LAYOUTS = ["subject huge, cropped by edges", "one word as the whole composition",
           "vertical band on the inline-start side", "diagonal wedge split",
           "concentric medallion center", "stacked grid of small panels",
           "one third text, two thirds image", "image behind a solid text block",
           "everything on a strict baseline grid", "empty center, type at edges"]
TYPES = ["one display word only", "short sentence as image", "numbers as heroes",
         "nastaliq line as focal point", "caps Latin + Persian pair",
         "hand-drawn letters, not a font", "index/metadata as texture"]
ANCHORS = ["a single object, huge", "a pair facing each other", "a crowd, one still figure",
           "an empty chair", "a skyline edge", "a hand entering the frame",
           "an abstract shape only", "no single object, only type"]
SETTINGS = ["a neighborhood bakery at closing time", "a bus stop with a torn schedule",
            "the inside of a repair shop", "a rooftop water tank at noon",
            "a night market corridor", "an empty classroom after exams",
            "a taxi panel with old stickers", "the metro's last car",
            "a bookshop's back shelf", "a hospital corridor bench"]
REGIONS = ["a southern-Tehran side street", "a Caspian rainy sidewalk",
           "a desert-edge town at dusk", "an old bazaar's copper lane",
           "a university campus in exam season", "a mountain village bus stop"]
CLASHES = [("one word as the whole composition", "no single object, only type"),
           ("one display word only", "short sentence as image")]
FIXED_COLOR = {"x-ray image", "thermal camera false colors", "thermal receipt printer"}


def pick(items, exclude):
    pool = [i for i in items if i not in exclude] or list(items)
    return rng.choice(pool)


def roll(kind: str, only: str | None, keep: dict, fixed_seed=None) -> dict:
    global rng
    if fixed_seed is not None:
        rng = random.Random(fixed_seed)  # reproducible
    if kind == "visual":
        axes = ["method", "color", "layout", "type", "anchor", "setting", "region"]
        # --only: truly isolate ONE axis — other axes come from the last seed
        if only:
            if only not in axes:
                print(f"unknown axis: {only} (choose from {', '.join(axes)})")
                raise SystemExit(2)
            prev = history.load("seed")
            prev = next((r["seed"] for r in reversed(prev)
                         if r.get("kind") == "visual" and only in r.get("seed", {})), None)
            if prev is None:
                print("no previous seed to keep — rolling a full seed first "
                      "(re-run --only afterwards)")
            seed = dict(prev or roll("visual", None, keep, fixed_seed) if prev is None else prev)
            src = {"method": sum(METHODS.values(), []), "color": COLORS,
                   "layout": LAYOUTS, "type": TYPES, "anchor": ANCHORS,
                   "setting": SETTINGS, "region": REGIONS}[only]
            used = set(history.recent_values("visual", only, 12))
            seed[only] = pick(src, used)
            seed.update(keep)
            return seed
        used12 = {a: set(history.recent_values("visual", a, 12)) for a in axes}
        seed = {}
        for a in axes:
            src = {"method": sum(METHODS.values(), []), "color": COLORS,
                   "layout": LAYOUTS, "type": TYPES, "anchor": ANCHORS,
                   "setting": SETTINGS, "region": REGIONS}[a]
            seed[a] = pick(src, used12[a])
        # clash retries
        for _ in range(200):
            lay, typ = seed["layout"], seed["type"]
            if not any((lay == c[0] and typ == c[1]) or (lay == c[1] and typ == c[0])
                       for c in CLASHES):
                break
            seed["type"] = pick(TYPES, {seed["type"]})
        if any(seed["method"] in m for m in FIXED_COLOR):
            seed["color"] = "the method's own colors"
        if rng.random() < 0.5:
            seed["anchor"] = rng.choice(["no single object, only type"])
        seed.update(keep)
        return seed
    if kind == "text":
        return {"voice": rng.choice(["blunt", "warm", "dry-witted", "poetic-spare", "documentary"]),
                "entry": rng.choice(["start in the middle of the action", "start with a number",
                                     "start with an object", "start with a quote"]),
                "register": rng.choice(["colloquial", "formal", "advertising", "scientific"])}
    return {"verb": rng.choice(["reframe", "interrupt", "document", "assemble", "erode", "amplify"]),
            "constraint": rng.choice(["one color only", "type as image", "found objects",
                                      "no images at all", "one idea per panel"]),
            "scale": rng.choice(["one poster", "a series of three", "a full campaign"]),
            "pressure": rng.choice(["tight deadline", "small budget", "client is unsure",
                                    "must print in one color"])}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("kind", nargs="?", default="visual", choices=["visual", "text", "idea"])
    ap.add_argument("--only", help="re-roll ONE axis, keeping the rest from the last seed of this kind")
    ap.add_argument("--seed", type=int, default=None, help="reproducible roll (SystemRandom is used without it)")
    ap.add_argument("--keep", action="append", default=[])
    ap.add_argument("--no-log", action="store_true")
    args = ap.parse_args()
    keep = {}
    for kv in args.keep:
        k, _, v = kv.partition("=")
        keep[k.strip()] = v.strip()
    seed = roll(args.kind, args.only, keep, fixed_seed=args.seed)
    for k, v in seed.items():
        print(f"{k}: {v}")
    if not args.no_log:
        history.add({"type": "seed", "kind": args.kind,
                     "seed": seed, "date": __import__("time").strftime("%Y-%m-%d")})
    return 0


if __name__ == "__main__":
    sys.exit(main())
