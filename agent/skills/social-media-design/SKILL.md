---
name: social-media-design
description: Instagram posts, stories, reel covers, carousels, YouTube thumbnails and other social graphics — mobile-first readability, safe zones, series consistency. Load for اینستاگرام / استوری / ریلز / کاور / کاروسل / سوشال مدیا requests.
license: MIT
---

# Social Media Design

## Format table (see references/composition/DIMENSIONS.md)

| Format | Size | Safe zones |
| --- | --- | --- |
| Feed post (portrait) | 1080×1350 | 60 px margins; avoid bottom 250 px (UI overlap) |
| Square | 1080×1080 | 60 px margins |
| Story / Reel | 1080×1920 | top 250 px & bottom 340 px (profile/CTA overlap); keep text ≥ 120 px from edges |
| Reel cover | 1080×1920, key art centered | title readable in both grid crop (1:1 center) and full view |
| Carousel slide | 1080×1350, shared template | slide 1 = hook; last slide = CTA |
| YouTube thumbnail | 1280×720 | readable at 210 px width preview |

## Mobile-first rules

- Design at 100% then **verify at 33%**: if the headline doesn't read at feed
  size, it's too small. Minimum body 30 px @1080, headline ≥ 88 px.
- Contrast: 4.5:1 minimum for body, 3:1 for large display text (check with the
  palette tool in `references/color/CONTRAST.md`).
- One message per slide/frame. Carousels: one idea per slide, number the slides
  (Persian digits ۱/۲/۳ …) for orientation.
- Faces/objects crop-safe: keep key subjects inside the middle 80%.

## Persian specifics

- Mixed fa/en copy: wrap Latin tokens (brand names, hashtags, @handles) in
  `<bdi>` or `dir="ltr"` spans — see `skills/rtl-design/SKILL.md`.
- Hashtags stay Latin and get isolated; Persian sentence punctuation ، ؟ ! —
  never western commas in Persian text.
- Persian digits in dates/statistics; Latin digits acceptable inside Latin
  islands (prices in Rial are written with Persian digits in Persian ads).

## Template discipline (carousels)

Build one HTML template with a slide parameter (or one file per slide sharing a
`<style>` block): constant logo position, constant palette, variable content.
Generate all slides, render all, and make a contact sheet:

```bash
python3 scripts/qa/make_contact_sheet.py examples/carousel/ --out contact.jpg
```

Inspect the sheet for consistency drift (colors, spacing, alignment) — series
consistency is the #1 carousel failure.

## QA checklist (in addition to the core loop)

- [ ] Readable at feed size (check 33% render)
- [ ] Nothing important under UI-overlap zones
- [ ] RTL correct with mixed Latin (parentheses don't flip)
- [ ] Cover works in 1:1 grid crop AND 9:16 full view
- [ ] CTA present and visually dominant
