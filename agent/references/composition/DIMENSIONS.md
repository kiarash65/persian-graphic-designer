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

## Products & Large-format

| Product | Trim mm | Canvas px | Logic |
| --- | --- | --- | --- |
| Business card (Iran) | 85×48 | 1085×649 @300dpi incl. 3mm bleed | body ≥8pt (~34px); text ≥3–5mm from cut |
| Roll-up stand | 850×2000 | 1024×2400 (~31dpi real size — standard large-format practice) | headline letters ≥5–8cm on paper |
| Street banner | 6000×1200 | 3000×600 (~25dpi real size) | one message + one CTA; headline ≥10cm letters |
| Product label (food) | 80×120 | 945×1417 @300dpi | legal fields: net weight, ingredients, license, producer |
| Round-sticker sheet | 150×100 | 1772×1181 @300dpi | 3 die-cut circles Ø45mm (3×Ø50=1773px > 1772px — does not fit; see sample 36 brief) |
| Event badge | 90×120 | 1063×1417 @300dpi | lanyard zone top 25mm; name ≥60px; role color bar |

Large-format canvases are **display canvases**: the on-screen px map to a low
effective dpi at real size (roll-up 1024×2400px on 850×2000mm ≈ 31dpi; street
banner 3000×600px on 6000×1200mm ≈ 13dpi) — distance viewing compensates and
this is standard large-format practice. **Text and shapes stay vector; for the
final print deliver the vector PDF** (`export_design.py --print`), not the
screen PNG. Details: `references/marketing/MARKETING_PRINCIPLES.md` +
`agent/skills/product-design/SKILL.md`.

Custom sizes: width×height in mm → px = mm × 300/25.4 (+ 35 px bleed each side).

## Reflow rule

Changing aspect ratio is a **redesign**, not a crop: re-derive the composition
for the new canvas (hierarchy, sizes, image crop). The `data-size` attribute in
the template signals the intended canvas to the render/validate scripts.
