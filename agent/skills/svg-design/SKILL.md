---
name: svg-design
description: Direct SVG design and engineering — building poster/artwork SVGs from scratch, editing/sanitizing/optimizing/validating SVG files, working with real vector tools. Load for /svg-design, SVG artwork, vector posters, or any SVG file surgery.
license: MIT
---

# SVG Design

## Build

- Author SVGs as real, editable documents: named groups (`<g id="text">`,
  `<g id="artwork">`), no filters for core content, coordinates you can edit.
- Persian text inside SVG: `<text>` with `font-family` from the catalog — set
  `direction="rtl"` and `text-anchor` deliberately; Latin tokens get
  `<tspan direction="ltr" unicode-bidi="isolate">`. Browser shaping handles
  joining; never reverse strings manually.
- Reuse shape/pattern generators instead of hand-placing hundreds of elements.

## Toolset (run them, don't describe them)

```bash
# validate structure + safety (scripts, event handlers, foreignObject)
python3 agent/scripts/svg/svg_tools.py validate design.svg

# strip scripts/handlers/external hrefs, then minify (comments, metadata, coord rounding)
python3 agent/scripts/svg/svg_tools.py sanitize raw.svg clean.svg
python3 agent/scripts/svg/svg_tools.py optimize clean.svg design.svg --precision 1

# transform / recolor / text-replace / compose / crop viewbox
python3 agent/scripts/svg/vector_edit.py design.svg out.svg --recolor "#B3402A" --rotate 5

# render + inspect (writes full + preview PNG, checks Persian text)
python3 agent/scripts/antialgorithm/check_svg.py design.svg --width 1080

# handmade treatment where the method justifies it
python3 agent/scripts/antialgorithm/rough.py design.svg design-rough.svg --amount 0.8 --seed 7
```

## QA

`check_svg.py` is the SVG equivalent of check_design: it renders with the real
fonts via Chromium, writes `*-check-full.png` + `*-check-small.png`, then checks
overflow/too-small/contrast per text node. Exit 1 = problems. **Always read the
rendered PNG afterwards** — the script is a floor, not the verdict.

## Editability contract

A delivered SVG must survive: sanitize → optimize → recolor → re-render without
breaking text shaping. Keep text as `<text>`/`<tspan>` (never outlines) so the
user can edit copy.
