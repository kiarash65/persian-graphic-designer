# Screenshot Testing

Screenshots are the QA backbone — and they must be REAL. Never fabricated,
never reported without actually being rendered and inspected.

## Agent outputs

```bash
python3 agent/scripts/render/render_design.py design.html --out design.png --scale 2   # full-size
python3 agent/scripts/validate/check_design.py design.html --expect 1080x1350          # + report
python3 agent/scripts/qa/make_contact_sheet.py <dir> --out sheet.jpg                   # series
python3 agent/scripts/antialgorithm/check_svg.py design.svg --width 1080               # SVG path
```

What check_design verifies in a real Chromium render: canvas size, per
(family,weight) font loading, text overflow, scroll overflow (skipped when
`overflow:hidden` legitimately clips decorative layers), clipping, text-block
overlap (ancestor-aware, `data-qa-allow-overlap` opt-out), broken images, and
**contrast sampled from real pixels** — decorative layers behind text are
seen, CSS-only contrast is only the floor.

For SVG artifacts, `check_svg.py` renders full + small previews and checks
invisible/overflow/too-small/contrast per text node (adapted from
mankidev/antialgorithm check.py to the Chromium stack).

Then: **read the PNGs with vision** — 100% and ~33%. The script is a floor.

## Manual Studio (GUI)

`python3 tests/manual-studio/gui_test.py` drives the real app: startup,
document presets, Persian text (rtl direction), font switching, shapes, drag
move, properties, undo, fa/en asset search + insert, pattern generator insert,
SVG export, PNG @2x download (dimensions verified), project save/open
round-trip, miniPaint round-trip (Layers API), SVG-Edit probe. Real screenshots
→ `tests/manual-studio/screenshots/`, JSON report → `reports/gui-report.json`.

## Where reports live

```
tests/agent/screenshots/    tests/agent/reports/    (visual-checks.json, font-validation.json, rtl-cases.json)
tests/manual-studio/screenshots/    tests/manual-studio/reports/    (gui-report.json)
```

CI (`.github/workflows/ci.yml`) runs: font validation → pytest → rendered 12-case
bidi suite → visual gate over every sample → Studio GUI tests.
