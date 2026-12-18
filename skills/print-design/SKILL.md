---
name: print-design
description: Print production — A-series sizes with bleed, safe margins, crop marks, dpi checks, print PDF export, RGB-vs-CMYK honesty, prepress workflow. Load for چاپ / A4 / A3 / بنر / تراکت / بروشور / فیلم و چاپ requests.
license: MIT
---

# Print Design

## Sizes & pixels (300 dpi, 3 mm bleed, 10 mm safe margin)

| Size | Trim (mm) | Canvas px (incl. bleed) | Safe text box (mm) |
| --- | --- | --- | --- |
| A4 | 210×297 | 2555×3579 | 190×277 centered |
| A3 | 297×420 | 3699×5201 | 277×400 |
| A2 | 420×594 | 5187×7236 | 400×574 |
| A1 | 594×841 | 7246×10190 | 574×821 |
| A0 | 841×1189 | 10190×14244 | 821×1169 |

Bleed: backgrounds/images extend to canvas edge; text/CTAs/logos stay inside
the safe box. Generate with `engine/print/PRINT_TEMPLATE.html` (bleed guides
visible in preview mode, hidden in export).

## Export

```bash
python3 scripts/render/export_design.py design.html --print A3 --out poster.pdf
# produces exact-size, zero-margin PDF + a 150dpi verification PNG
```

- Verify the PDF page size (pdfinfo: 303.6×426.6 pt for A3+bleed etc.) and
  visually inspect the rendered PNG.
- Provide an **actual-size preview** at 96 dpi for the user's screen check.

## DPI discipline

- Raster images inside the layout: ≥ 300 dpi at final print size
  (`check_design.py --print A3` warns below 250 dpi). Upscaling can't invent
  detail — prefer vector or regenerate.
- Charts/logos: vector (SVG) always.

## Color honesty (RGB vs CMYK)

HTML/Chromium renders RGB. Do **not** label an RGB PDF as CMYK. Options:

1. Deliver RGB PDF and warn the user: colors may shift in conversion; avoid
   saturated greens/reds for large fills.
2. Optional prepress: `scripts/export/cmyk_prepress.py` converts the exported
   raster/PDF to CMYK via ICC (LittleCMS) when installed — clearly marked as
   a conversion step, output named `*-cmyk.pdf`.

## Persian print specifics

- Persian digits & Jalali dates in print copy; «،» spacing.
- Nastaliq at print sizes: ≥ 60 pt or don't use it.
- Check diacritic clearance after print scaling (line-height ≥ 1.6).
- Flaps/folds (brochure): map panels RTL — cover on the RIGHT for Persian readers.

## Checklist before delivery

- [ ] Bleed 3 mm everywhere background reaches edge
- [ ] Text ≥ 5 mm from trim, ≥ 10 mm safe margins
- [ ] Raster dpi ≥ 250 (300 preferred)
- [ ] PDF page size exact, marks correct
- [ ] RGB/CMYK status stated explicitly in the delivery note
