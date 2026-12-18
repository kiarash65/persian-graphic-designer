# RTL Guide — real examples and troubleshooting

## The skeleton (non-negotiable)

```html
<html dir="rtl" lang="fa-IR">
```

CSS: logical properties only — `margin-inline-start`, `padding-inline-end`,
`inset-inline-start`, `border-inline-start`, `text-align: start/end`.

**Important Chromium lesson (found during this project's QA):** logical
insets on an element resolve against **its own** writing mode. An element with
`direction: ltr` inside an RTL page treats `inset-inline-end` as the *right*
edge, not the left. If you set `direction` on a positioned element, use
`<bdi>` for its content instead and let the element inherit RTL — see
`examples/agent-generated/04-product-ad/design.html` (the `N°04 — 50ml` badge).

## Full-width absolute strips in RTL

A `position: absolute` element with `width: 100%` in an RTL page starts at the
RTL static position and spills **left** beyond the canvas by the padding
amount (observed x = −96 in our QA). Correct form:

```css
.strip { position: absolute; inset-inline: 0; }   /* spans exactly */
```

## Latin islands — where bidi breaks

| Content | How to isolate |
| --- | --- |
| Product names, versions, emails, URLs, @handles | `<bdi>Firefox 128</bdi>` |
| Numbers with direction semantics (٪, +, ×, dates as stored) | `<bdo dir="ltr">+۳۵٪</bdo>` or Persian digits directly |
| Hash tags with underscores | `<bdi dir="ltr">#پوستر_فارسی</bdi>` |

Classic failures (all covered by `tests/agent/rtl/render_rtl_cases.py`, 12 cases):

- Parentheses flip: «(Stable)» becomes «)Stable(» — solved by `<bdi>`.
- Trailing punctuation jumps to the wrong side after a URL.
- Phone numbers re-order their segments.
- Mixed-digit styles inside one sentence (use ONE digit style per design).

## Troubleshooting

| Symptom | Cause | Fix |
| --- | --- | --- |
| Persian letters join wrongly | `letter-spacing` on Persian text | remove it (Latin islands may keep tracking) |
| Text spills beyond canvas on the left | abs element with `width: 100%` | use `inset-inline: 0` |
| LTR badge lands on the wrong side | logical inset on a `direction:ltr` element | move `direction` into a `<bdi>` child |
| «می شود» instead of «می‌شود» | space instead of ZWNJ (U+200C) | run `agent/scripts/validate/check_orthography.py` |
| Persian shows as boxes (tofu) | font lacks Persian glyphs | use families flagged `فارسی ✓` in the catalog |
| Reversed-looking sentences in exports | manual string reversal somewhere | NEVER reverse strings; report as a bug if seen |

## Verification

```bash
python3 agent/scripts/validate/validate_rtl.py design.html   # structural checks
python3 tests/agent/rtl/render_rtl_cases.py                  # 12 rendered cases + contact sheet
```

Then read `tests/agent/screenshots/rtl-cases-sheet.jpg` — DOM checks prove structure,
only the rendered image proves the visual truth.
