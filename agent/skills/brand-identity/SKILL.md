---
name: brand-identity
description: Brand profile system and identity design — storing/loading brand colors, fonts, tone and restrictions; sample brand included. Load for brand kit, visual identity, or when the user references a stored brand.
license: MIT
---

# Brand Identity

## Brand profiles

Profiles live in `brands/brands.yaml` (index) + one YAML per brand. Schema:

```yaml
id: sample-kaargah
name: کارگاه
logo: brands/sample-kaargah/logo.svg          # real vector, never AI-generated
colors:
  primary: "#1B4D3E"
  secondary: "#E8C46B"
  accent: "#B3402A"
  neutrals: ["#111111", "#F5F1E8"]
typography:
  headlines: { family: estedad, weights: [700, 900] }
  body: { family: vazirmatn, weights: [400, 500] }
  latin: { family: Inter }
tone_of_voice: [فرهنگی, رسمی]
audience: "هنرمندان مستقل تهران، ۲۵-۴۰ سال"
restrictions:
  - "لوگو هرگز روی پس‌زمینه‌ی شلوغ بدون اسکریم"
  - "بدون رنگ صورتی"
preferred_styles: [persian-heritage, modern-editorial]
previous_designs: []                          # filled as designs accumulate
```

- A **sample profile** (`brands/sample-kaargah.yaml`) exists to demonstrate the
  schema — never force it on a user brief.
- Load the selected brand before design; inherit colors/typography/tone, but
  keep creative flexibility (brief overrides brand when justified — say so).
- Save new profiles on request: copy schema, fill from user's assets, validate
  contrast pairs (`references/color/CONTRAST.md`).

## Identity design (when building a kit)

A minimal identity kit = logo (SVG), palette (primary/secondary/accent/neutrals
with contrast matrix), typography system (headlines/body/latin + scale), tone
of voice (registers from `skills/persian-writing`), and 2-3 application mockups
(card, story cover, poster) rendered as editable HTML.

Never deliver raster-only logos. Never invent brand history or fake clients.
