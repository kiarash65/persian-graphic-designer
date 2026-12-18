---
name: graphic-design
description: Core graphic design workflow — design brief, composition, hierarchy, color, and rendering pipeline for any static visual (poster, ad, banner, cover). Load this first for every design request; it orchestrates the other specialist skills.
license: MIT
---

# Graphic Design — Core Workflow

## 1. Design brief (always first)

Fill every field before opening a reference file. If the user has not given a
value, infer a professional default and state it; mark genuinely unknowable
facts as `【placeholder】`.

```
OBJECTIVE     what must this design achieve?
AUDIENCE      who sees it, in what context, at what size?
PRIMARY MSG   the ONE thing they must read/feel first
SECONDARY     supporting info (kept smaller)
ACTION        what should they do next (CTA)?
FORMAT        social / print / presentation → dimensions
LANGUAGE      fa / en / bilingual → fonts + RTL requirements
TONE          formal / playful / luxury / scientific / cultural …
CONSTRAINTS   brand colors/fonts, logo, required legal text
IMAGES        needed? generated artwork / product photo / none
PRODUCTION    screen-only, or print (bleed, CMYK note)?
```

Classify every piece of content: **required** (facts, CTA), **optional** (may be
dropped if crowded), **decorative** (ornament only), **unknown** (placeholder).

## 2. Creative direction

If the user hasn't fixed a style, propose **3–5 genuinely different directions**
(see `skills/art-direction/SKILL.md`), each with concept, composition, font
pairing, palette and why it fits the audience. Do not offer three recolorings
of one layout. Then render the chosen (or best-recommended) direction.

## 3. Composition rules

- One dominant element per design. If everything shouts, nothing is heard.
- Hierarchy order: primary visual/headline → secondary headline → support → CTA → metadata.
- Margins: ≥ 6% of canvas width. Never touch text to edges.
- Persian layout mirrors composition: the eye enters top-**right**. Weight the
  right side for entry elements, left side for end-of-scan items (logo, footer).
- Negative space is a design element; plan it, don't leave it by accident.
- Grid: use a simple 6- or 12-column grid (see `references/composition/DIMENSIONS.md`).

## 4. Build (HTML)

Copy `engine/rendering/TEMPLATE.html` — it has the RTL skeleton, font loading
via the repo catalog, safe-area guides and export metadata. Keep text real,
images as `<img>`, decorative shapes as CSS/SVG.

## 5. Render + inspect + refine (mandatory)

```bash
python3 scripts/render/render_design.py design.html --out design.png --scale 2
python3 scripts/validate/check_design.py design.html --expect 1080x1350
python3 scripts/validate/check_orthography.py design.html
```

**Read the PNG with vision.** Look for: overflow, clipping, overlap, tofu boxes,
bidi breakage (parentheses, mixed Latin), crowding, weak hierarchy, muddy
contrast. Fix the source, rerender, re-inspect. Iterate until clean — then run
`skills/design-critique/SKILL.md` for the full review before delivery.

## 6. Deliver

Sources (editable HTML + assets) + exports (PNG 1x/2x, PDF if asked) +
a short rationale: concept, fonts and why, palette with hex codes, hierarchy
notes, and any placeholders the user must fill.
