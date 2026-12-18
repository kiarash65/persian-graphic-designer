---
name: typography
description: Typography for Persian+Latin design — type scales, pairing discipline, sizes for legibility, display vs text fonts, Latin-in-Persian handling. Load for any typography-sensitive design.
license: MIT
---

# Typography

## Persian-first type scale (base 1080-width canvas)

| Role | Size | Line-height | Notes |
| --- | --- | --- | --- |
| Display (poster) | 120–400 px | 0.95–1.1 | display fonts only (Lalezar, Estedad Black, Reem Kufi) |
| H1 | 72–96 px | 1.15 | |
| H2 | 48–60 px | 1.25 | |
| Body | 30–36 px | **1.8–2.0** | Persian needs tall line-height for diacritic clearance |
| Caption | 22–26 px | 1.6 | ≥ 22 px or it dies on mobile |
| Metadata | 18–22 px | 1.5 | |

- **No letter-spacing on Persian** (joining breaks); tracking Latin islands is fine.
- Numbers in headlines: Persian digits for Persian text, uniform width for tables.

## Pairing discipline

Load `skills/font-management/SKILL.md` for the catalog + engine. Rules:

1. Contrast by **category or weight**, not by two similar sans faces. Display
   (Lalezar/Reem Kufi) ↔ text (Vazirmatn/Gandom) contrasts well; Vazirmatn+Shabnam is mush.
2. Two families per design, three max (third = monospace/Latin accent).
3. Nastaliq (Gulzar, IranNastaliq, Noto Nastaliq Urdu) = poetry/heritage
   accents only, huge sizes, lots of room — it shreds at small sizes and
   collapses if lines are tight.
4. Arabic-only fonts (Almarai, Cairo — see catalog `language_support`) may be
   usable but are **not** listed as Persian-complete; prefer Persian-complete
   families for primary Persian text.
5. Pair Latin deliberately (Inter/Roboto/system) with the Persian face by
   weight match: Persian 700 ↔ Latin 700.

## Latin inside Persian

- Same optical size: Latin x-height differs; test visually, size Latin islands
  +2–4% if needed.
- Keep Latin in `<bdi dir="ltr">` islands (see `skills/rtl-design`).

## Craft details

- ج сопровождение: «؟» and «!» get a space **before**, not after (فارسی؟ بله).
-悬挂 punctuation: pull quotes/numbers into the margin for editorial looks.
- Justified Persian: avoid `text-align: justify` for display sizes; browsers
  don't do Persian kashida justification — it produces ugly spacing. Use ragged
  right (i.e., text-align: start).
- Never set Persian all-caps equivalent (there isn't one; "uppercase" hacks
  distort Arabic-script forms — do not apply text-transform to Persian).
