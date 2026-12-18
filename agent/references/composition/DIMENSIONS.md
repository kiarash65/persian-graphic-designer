# Dimensions & Safe Zones

All sizes in CSS pixels at 1x (design at this size; export at 2x for quality).

## Social

| Format | Canvas | Safe zone (keep text inside) | UI-overlap (avoid) |
| --- | --- | --- | --- |
| Instagram portrait | 1080×1350 | 60 px margins | bottom 250 px, right 180 px (icon column in RTL UI) |
| Instagram square | 1080×1080 | 60 px margins | bottom 220 px |
| Story / Reel | 1080×1920 | 120 px side margins | top 250 px, bottom 340 px |
| Reel cover | 1080×1920 | center 1:1 (1080×1080) must work standalone | — |
| Carousel | 1080×1350 per slide | 60 px margins | as portrait |
| YouTube thumbnail | 1280×720 | 40 px margins | right 320 px (duration badge) |
| Banner | 1920×1080 | 80 px margins | — |
| Twitter/X post | 1600×900 | 60 px margins | — |

## Print (300 dpi)

| Size | Trim mm | Canvas px (with 3 mm bleed) | Safe box mm |
| --- | --- | --- | --- |
| A4 | 210×297 | 2555×3579 | 190×277 |
| A3 | 297×420 | 3699×5201 | 277×400 |
| A2 | 420×594 | 5187×7236 | 400×574 |
| A1 | 594×841 | 7246×10190 | 574×821 |
| A0 | 841×1189 | 10190×14244 | 821×1169 |
| Business card | 85×48 | 1085×649 | 75×38 |

Custom sizes: width×height in mm → px = mm × 300/25.4 (+ 35 px bleed each side).

## Reflow rule

Changing aspect ratio is a **redesign**, not a crop: re-derive the composition
for the new canvas (hierarchy, sizes, image crop). The `data-size` attribute in
the template signals the intended canvas to the render/validate scripts.
