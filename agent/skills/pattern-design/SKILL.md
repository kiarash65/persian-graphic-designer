---
name: pattern-design
description: Procedural pattern and decorative-geometry generation — 13 generator types (topographic, mandala, rosette, spirograph, guilloche, blobs, waves, halftone, grid, tessellation, lattice, woven, stars) with reproducible seeds. Load for /pattern-design, backgrounds, textures, tile geometry.
license: MIT
---

# Pattern Design

## Generator (single entry point)

```bash
python3 agent/scripts/patterns/generate_pattern.py --type mandala --seed 7 \
    --size 1000 --density 0.5 --complexity 6 --color "#16264C" --accent "#D9A441" \
    --rotation 12 --out pattern.svg
```

Types: topographic · mandala · rosette (شمسه skeleton) · spirograph · guilloche
· blobs · waves · halftone · grid · tessellation (hex) · lattice · woven · stars.

Every parameter is embedded as `data-pattern='{...}'` in the SVG — the pattern
is exactly reproducible; record the JSON in the design brief.

## Craft rules

- Patterns are **structure, not noise**: one pattern per design, placed with
  intent (background field, band, medallion) — never five patterns colliding.
- Contrast discipline: pattern layer ≤ 30% of the type's contrast; put body
  text on a solid scrim over any pattern.
- Persian geometry: rosette/8-fold star patterns fit cultural briefs; for
  commercial briefs prefer topographic/halftone/lattice.
- Reproducibility: same seed + same params = same file. When a pattern fails
  QA, fix by re-rolling the seed or adjusting density/scale — then record both.
- Insert into HTML designs as `<img src="pattern.svg">` or inline `<g>`;
  into SVG designs via `vector_edit.py --insert pattern.svg`.

## QA

`check_svg.py` on any design carrying a pattern (text legibility over pattern
is the #1 failure), then read the render.
