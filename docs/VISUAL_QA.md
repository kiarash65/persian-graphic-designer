# Visual QA — the screenshot inspection workflow

A valid HTML file is NOT a good design. Every deliverable passes **both**
scorecards (see `skills/design-critique/SKILL.md` for the scoring sheet).

## 1. Scripted checks (deterministic)

```bash
python3 agent/scripts/validate/check_design.py design.html --expect 1080x1350
python3 agent/scripts/validate/check_design.py design.html --expect 3699x5201 --print A3
python3 agent/scripts/validate/check_orthography.py design.html
python3 agent/scripts/validate/validate_rtl.py design.html
```

`check_design` renders the file in real Chromium and checks:
- exact canvas size (from `data-size` or CSS) vs expectation
- fonts actually used are loaded (per family+weight, not just declared)
- text overflow beyond canvas, scroll overflow (skipped when `overflow:hidden`
  clips decorative layers — e.g. rotated constructivist wedges)
- clipping by `overflow:hidden`, overlapping text blocks (ancestor-aware,
  `data-qa-allow-overlap` opt-out for intentional layering)
- broken images
- **contrast sampled from real pixels**: flagged pairs are re-measured with the
  element's true background (decorative layers included) — CSS-only contrast
  is a floor, pixels are the truth
- print dpi when `--print` (≥250 required, 300 preferred)

## 2. Visual inspection (the human-like pass)

Render, then **read the PNG**:
```bash
python3 agent/scripts/render/render_design.py design.html --out screenshot.png --scale 2
```
Check at 100% and ~33%: hierarchy in one glance, crowding, dead zones,
tofu/broken shaping, bidi breakage, contrast feel, alignment discipline,
brand consistency. Fix the source, rerender, re-inspect. Screenshots for
revisions: `tests/agent/screenshots/<design>-{before,after}.png`.

## 3. Batch gates

```bash
python3 tests/visual/run_visual_checks.py     # all examples → tests/reports/visual-checks.json
python3 tests/rtl/render_rtl_cases.py         # 12 bidi stress cases + contact sheet
python3 agent/scripts/qa/make_contact_sheet.py examples/10-carousel/ --out sheet.jpg
```

## 4. Report format

Every design directory carries `qa-report.md` with the **raw output** of the
three checkers (not paraphrased results), plus the list of defects found and
fixes applied. Sample defects caught during the v0.1.0 build (real examples):

- carousel slide wrapping a 2-line dates block over the footer → shortened copy
- luxury ad's headline wrapping to two lines and colliding with the footer
- constructivist poster's wedges mirroring the wrong side (cream title on cream)
- `width:100%` absolute strips spilling −96px in RTL → `inset-inline: 0`
- transparent-background false contrast in the checker itself → pixel sampling

## 5. What must never pass

- A screenshot never inspected by vision
- Scores awarded because "the HTML is valid"
- `qa_pass` claimed without the report file existing
