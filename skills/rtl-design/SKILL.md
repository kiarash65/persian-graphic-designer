---
name: rtl-design
description: True RTL/bidi engineering for Persian designs — structural RTL skeletons, CSS logical properties, Unicode BiDi islands (URLs, phones, mixed text), SVG/PDF RTL, and a rendered RTL test suite. Load for EVERY design containing Persian.
license: MIT
---

# RTL Engineering

Attribution: engineering principles influenced by [Baghlani/rtl-design](https://github.com/Baghlani/rtl-design) (Apache-2.0) — direction-at-root, logical properties, bidi isolation, and stress-testing.

## Principles

1. **Direction once, at the root**: `<html dir="rtl" lang="fa-IR">`. Never fake
   RTL with `text-align: right`, floats, or manual character reversal.
2. **Logical properties only**: `margin-inline-start`, `padding-inline-end`,
   `inset-inline-start`, `border-inline-start`, `text-align: start/end`.
   Physical `left/right` is a bug unless it is a genuinely physical property
   (a printed page edge, a compass direction).
3. **Mirroring rules**: layout mirrors; directional icons (arrows for "next",
   back chevrons) mirror; **never mirror** clocks, media controls, logos,
   phone numbers, code.
4. **Bidi islands**: Latin/URL/email/code tokens inside Persian text get
   isolated — `<bdi>`, `dir="ltr"` span, or `unicode-bidi: isolate`. This
   prevents the classic failures: flipped parentheses «(Firefox)» → «)Firefox(»,
   trailing punctuation jumping sides, phone numbers reordering.

```html
<p>نسخهٔ <bdi>Firefox 128</bdi> منتشر شد و <bdi dir="ltr">+35%</bdi> رشد داشت.</p>
```

5. **Digits**: Persian digits (۰-۹) inside Persian copy; Latin digits inside
   LTR islands. Mixed-digit styles in one sentence are a defect.
6. **ZWNJ survives the pipeline**: storage → template → render; do not let
   editors, minifiers or search-replace strip U+200C.

## Skeleton (also in engine/rendering/TEMPLATE.html)

```css
:root { --dir: rtl; }
html[dir="rtl"] { text-align: start; }
.island-ltr { direction: ltr; unicode-bidi: isolate; }
bdi { unicode-bidi: isolate; }
```

## SVG, PDF, charts

- SVG `<text>`: set `direction="rtl"` and `text-anchor` accordingly; for mixed
  tokens use `<tspan>` with `direction: ltr; unicode-bidi: isolate`.
- PDF export via Chromium (`page.pdf`) preserves the rendered bidi — never
  post-process text in the PDF.
- Chart axes: Persian labels right-aligned; see `skills/infographic-design`.

## Test suite (mandatory for new layouts)

```bash
python3 scripts/validate/validate_rtl.py design.html          # DOM-level checks
python3 tests/rtl/render_rtl_cases.py                        # 12 rendered bidi cases + contact sheet
```

The stress set (rendered, then visually inspected): Persian sentence + URL,
English product name, phone number, date + Jalali digits, parentheses around
Latin, percentages, version numbers, scientific notation, long mixed headline,
nested quotes, email in footer, hashtag island. Read the contact sheet image —
DOM checks alone do not prove visual correctness.
