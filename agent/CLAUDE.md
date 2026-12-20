# CLAUDE.md

Claude Code integration entry point for **persian-graphic-designer**.

## What this repo is

A Persian-first professional graphic design system packaged as Agent Skills:
20 specialist skills, a 42-style reference library, a license-verified Persian
font catalog (70+ families), an HTML/SVG rendering engine with export pipeline,
RTL/bidi test tooling, a clarify-then-design engagement protocol with honest
delivery reviews, and a screenshot-based design QA loop.

## Quick start

```bash
# install deps + validate fonts + render one sample
bash agent/scripts/setup.sh

# render an existing design and inspect it
python3 agent/scripts/render/render_design.py examples/01-typography-poster/design.html \
    --out /tmp/poster.png --scale 2
```

## Where to read what

| Task | Read |
| --- | --- |
| Any design request | `SKILL.md` (router) |
| Poster / print | `agent/skills/poster-design/SKILL.md` + `agent/skills/print-design/SKILL.md` |
| Business card / banner / label / badge | `agent/skills/product-design/SKILL.md` |
| Instagram / story / reel | `agent/skills/social-media-design/SKILL.md` |
| Persian copy & orthography | `agent/skills/persian-writing/SKILL.md` |
| RTL / bidi engineering | `agent/skills/rtl-design/SKILL.md` + `docs/RTL_GUIDE.md` |
| Fonts & pairing | `agent/skills/font-management/SKILL.md` + `docs/FONT_CATALOG.md` |
| Visual style choice | `references/styles/INDEX.md` (42 style grammars) |
| QA before delivery | `agent/skills/design-critique/SKILL.md` + `docs/VISUAL_QA.md` |
| Adding fonts | `docs/CUSTOM_FONTS.md` |

## Commands the user may type

`/poster` `/persian-poster` `/instagram-design` `/reel-cover` `/carousel`
`/infographic` `/brand-kit` `/design-review` `/font-manager` — map them to the
matching skill above. If slash commands are unavailable, the Persian/English
request text routes to the same skills via `SKILL.md`.

## Non-negotiables (enforced by tests, checked by review)

1. RTL skeleton: `<html dir="rtl" lang="fa-IR">`, logical CSS properties only.
2. Persian text is browser-rendered text — never pixels from an image model.
3. Orthography: Persian ی/ک, ZWNJ, Persian digits in Persian copy —
   `python3 agent/scripts/validate/check_orthography.py <html>` must pass.
4. No invented facts. Placeholders are `【…】` and must be reported to the user.
5. Engagement: clarify ambiguous requests before designing (freedom level
   included) and end every delivery with the consultant block
   «کم دارد / اضافه دارد / تصمیم‌های حدسی / بعدی چه؟»
   (references/engagement/CONSULTANT_REVIEW.md, gated by
   `check_consultant_review.py`).
6. Screenshot inspection is mandatory before delivery; keep before/after PNGs
   in `tests/agent/screenshots/` for revisions.
7. Font licenses: bundle only `resources/fonts/open/**`; never commit `resources/fonts/local/`.
