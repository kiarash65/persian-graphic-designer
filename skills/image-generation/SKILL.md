---
name: image-generation
description: Provider-independent AI image generation for artwork, backgrounds, product shots and textures — without text; compositing rules with the HTML rendering engine. Load when a design needs photographic/illustrated artwork the agent cannot draw in SVG/CSS.
license: MIT
---

# Image Generation (Optional, Provider-Independent)

The rendering engine never depends on an image model. When the host environment
offers one (built-in generation, MCP tool, API adapter in
`engine/image-adapters/`), use it for **artwork only**.

## Division of labor (iron rule)

| Image model makes | HTML/SVG engine makes |
| --- | --- |
| photography, product shots | ALL typography (Persian & English) |
| illustration, 3D subjects | logos, icons, QR codes |
| backgrounds, textures | dates, prices, CTAs, specs |
| visual metaphors, artistic scenes | captions, charts, structured info |

**Never** ask a model to render Persian text — connected-script corruption is
near-certain, and even correct-looking output is unverifiable glyph by glyph.
Typography stays an independent, editable text layer above the artwork.

## Prompting artwork (no text!)

- State "no text, no letters, no typography" explicitly in every prompt.
- Provide: subject, medium (photo/3D/illustration), lighting, palette (hex),
  mood, composition hint (negative space where the headline will sit).
- Leave the text zone quiet: flat area, gradient, or blur — typography needs a
  resting place.

## Compositing

1. Save generated art to the design folder (`assets/`), keep the prompt in the
   design's `brief.md` for reproducibility.
2. Insert as `<img>` layer with `alt=""`; overlay a scrim if text sits on it
   (`linear-gradient` block at ≥ 60% opacity under body text).
3. Treat: crop, scale, duotone via CSS filters, mask — but keep the original
   file untouched in the repo.

## Rights & honesty

- Never use copyrighted images without permission; prefer generated art,
  CC0 sources, or pure CSS/SVG.
- If no image capability exists, say so and design with SVG/CSS artwork — a
  strong typographic design beats a fake stock-photo placeholder.
- Never claim a generated image is a real product photo. Sample designs must
  mark fictional products as نمونه.
