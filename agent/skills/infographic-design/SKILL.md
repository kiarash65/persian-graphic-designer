---
name: infographic-design
description: Infographics and structured information design — RTL diagrams, data visualization labels, process flows, comparison layouts, scientific infographics. Load for اینفوگرافیک / نمودار / آمار / step-by-step / مقایسه requests.
license: MIT
---

# Infographic Design

## Before designing

Ask (or infer) the **information shape**: sequence (steps), hierarchy (org/level),
comparison (A vs B), distribution (stats), process (flow), geography (map), or
timeline. The shape chooses the layout — never force data into a generic grid.

## Structure

1. **Title** (states the conclusion, not the topic: «۳ برابر شدن فروش» not «نمودار فروش»)
2. **Subtitle/scope** (period, source, unit)
3. **Body** — the structure chosen above, one focal statistic or node dominant
4. **Legend/footnotes/source** — smallest, honest, never removed

## RTL data rules (critical)

- Axis labels, legends, captions: Persian, right-aligned; numbers may be
  Persian digits — pick ONE digit style per chart and stay consistent.
- For SVG charts keep text as `<text>` with `direction: rtl; unicode-bidi: plaintext`
  or wrap Latin tokens in `<bdi>`. Never reverse Persian strings manually.
- Flow direction for Persian readers: right → left. Arrows and step numbers
  (۱ ۲ ۳) flow rightward-to-leftward; timelines run right (past) → left (future)
  unless the brief demands otherwise.
- Percentages inside Persian sentences: «۴۵٪» (Arabic percent sign ٪ or
  "درصد") — never "٪45".

## Charts

Build charts as inline SVG (editable) or HTML/CSS bars — NOT as generated
images. For complex datasets write a small script to emit SVG paths, verify
numbers against the source data (do all arithmetic in code), then render.

## Color & encoding

- Encode data with lightness steps of ONE hue before adding hues.
- Categorical palette ≤ 6, checked for 3:1 separation
  (`references/color/CONTRAST.md`). Add direct labels; legends are the fallback.

## QA additions

- Every number in the design re-verified against source data in code.
- Render at final size AND 50% — labels must still be legible (≥ 22 px @1080 width).
- RTL test suite: `python3 scripts/validate/validate_rtl.py examples/<design>.html`
