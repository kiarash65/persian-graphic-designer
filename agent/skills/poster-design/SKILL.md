---
name: poster-design
description: Poster design workflow — typographic posters, event posters, cultural and advertising posters, wall/scene composition for A-series print or digital display. Load for پوستر / poster / تابلو / A3 / A2 requests.
license: MIT
---

# Poster Design

A poster must communicate in 3 seconds at 3 meters. Everything serves one
visual idea. The full rule set — hierarchy, thirds/power-point placement,
negative-space budget, type scale, figure-ground, common mistakes — lives in
`references/composition/POSTER_PRINCIPLES.md` (research-backed). Read it for
the *why* before composing; this file is the workflow.

## Decision sequence

1. **Poster type** → event / typographic / advertising / cultural / scientific.
   Each has a different information load (see `references/composition/POSTER_INFO_MAP.md`).
2. **Dominant idea** — pick ONE: a word set huge, a shape, an image, a metaphor.
   Posters fail when the headline and the image compete for the same slot.
   Name the placement precisely: the hero sits on a thirds power-point, the
   supporting elements run ~1/3 of its scale, 30–40% of the canvas stays
   negative space (POSTER_PRINCIPLES §2–3, §6).
3. **Format** — print A-series (`skills/print-design/SKILL.md` for bleed/marks)
   or digital (default 1080×1350; wall displays often 1080×1920).

## Persian typographic poster patterns

- **Stretched single word**: one Persian word at 60–80% canvas height
  (Lalezar / Estedad Black / Reem Kufi), rest of the info as a quiet column.
- **Vertical stack**: headline, thin rule, supporting line — right-aligned,
  generous line-height (1.9), Persian digits for dates.
- **Kashi/ز ساختاری**: text as structure — words forming a grid or shape;
  only for cultural/artistic briefs, never for information-dense events.
- **Image + inset type block**: artwork dominates, text sits in a solid block
  (never directly over busy image areas without a scrim).

## Information template (event poster)

```
main title        ← 64–140 px, display font
subtitle/kicker   ← 24–32 px
date & time       ← Persian digits, 28–36 px, high visibility
venue             ← 24–30 px
key speakers/acts ← optional, ≤ 24 px
price/CTA         ← distinct block
footer (sponsor/website) ← ≤ 20 px, low contrast
```

Drop what doesn't fit — a poster with 12 lines is an ignored poster. Mark
unknown fields `【تاریخ؟】` and tell the user.

## Font & color

- Pair one display + one text font (`scripts/fonts/pairing.py --use posters`).
- 1 background + 1 dominant + 1 accent color max.
- Test readability: render, then view the PNG at 25% zoom — title must still
  read. Run the blur test too (POSTER_PRINCIPLES §4): blur the render; whatever
  survives is your hierarchy — if it is not what you meant, redo the composition.

## Print notes

A3 = 297×420 mm → at 300 dpi = 3508×4961 px (+3 mm bleed). Render HTML at that
pixel size, keep safe margins ≥ 10 mm, run
`python3 scripts/render/export_design.py design.html --print A3 --out poster.pdf`.
Never label RGB as CMYK; see the prepress section of `skills/print-design`.
