---
name: design-critique
description: Independent design critic — technical scorecard (scripted checks) + visual scorecard (actual screenshot inspection), severity-ranked defects, review log. Load for design review, بهبود طرح, and as the final QA gate for every design.
license: MIT
---

# Design Critic

Every rendered output gets reviewed twice: by code, then by eye. A valid HTML
file is NOT a good design — the visual scorecard is the one that counts.

## 1. Technical scorecard (scripted, deterministic)

```bash
python3 scripts/validate/check_design.py design.html --expect 1080x1350 [--print A3]
python3 scripts/validate/check_orthography.py design.html
python3 scripts/validate/validate_rtl.py design.html
```

Checks: exact dimensions, font loading (`document.fonts`), text overflow,
element clipping beyond canvas, horizontal overflow, overlaps of text blocks,
missing glyphs (tofu), RTL structural rules, orthography, image loading, dpi
(for print). Output: JSON report → `tests/reports/<design>.json`.

## 2. Visual scorecard (read the actual screenshot)

Inspect the PNG at 100% and 33%. Score each 0–5 with a one-line reason:

| Axis | Question |
| --- | --- |
| Composition | Does one element dominate? Is the grid honest? |
| Typography | Correct shaping? Sizes/weights rhythm? Pairing works? |
| Readability | Text readable at 33% zoom? Contrast ≥ 4.5:1? |
| Hierarchy | 1-second / 3-second / 10-second reading order works? |
| Balance & space | Crowded? Dead zones? Alignment consistent? |
| Color harmony | Palette coherent? Accent used sparingly? |
| Brand consistency | (if branded) matches profile? |
| Image quality | Artwork sharp, no artifacts, no text baked in? |
| Persian orthography | ZWNJ, ی/ک, digits, punctuation correct? |
| RTL correctness | Parentheses/mixed-Latin correct? Nothing manually reversed? |

For posters add these checks (rules: `references/composition/POSTER_PRINCIPLES.md`):
blur test (what survives the blur = the hierarchy), negative-space budget
(≥30%, minimalist ~60%), hero on a named thirds power-point with supporting
elements at ~1/3 scale, exactly one CTA, headline ≥ 2× body size.

Total /50. Below 35 = revise. Never award visual points because the HTML is valid.

## 3. Defect log & loop

```
| # | severity (blocker/major/minor/nit) | defect | fix applied | rerendered? |
```

Fix blockers and majors → rerender → re-inspect (both scorecards). Keep
before/after screenshots in `tests/screenshots/<design>-{before,after}.png` and
the review log in `tests/reports/<design>-review.md`.

## 4. Delivery gate (all must pass)

- [ ] Consultant block written per `references/engagement/CONSULTANT_REVIEW.md`
      (element-level items with 🔴🟡🟢 + «بعدی چه؟»); for repo samples it must
      pass `check_consultant_review.py`
- [ ] Both scorecards ≥ 35/50 (visual is authoritative)
- [ ] 0 blockers, 0 majors open
- [ ] Orthography + dimension + RTL checks pass
- [ ] Placeholder `【…】` items listed for the user
- [ ] Sources + exports present; rationale paragraph written
