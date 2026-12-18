# Quality & Gaps — honest scorecard (v0.1.0, two-product baseline)

Scores are evidence-backed; nothing inflated. Evidence paths given per row.

| Area | Score | Evidence | Weakest point |
| --- | --- | --- | --- |
| Agent implementation | **8/10** | 19 skills + 24 runnable scripts; all gates green in CI; samples produced by the pipeline | five-question flow & bridges not exercised by automated tests |
| Agent design quality | **7.5/10** | 12 samples, every one rendered + QA'd (qa-report raw outputs); samples 11-12 through the new check_svg | samples 1-10 predate check_svg; product-photographic scenarios are vector stand-ins |
| Manual Studio functionality | **8/10** | 15/15 Playwright steps, 0 console errors (tests/manual-studio/reports/gui-report.json) | layers reorder is button-based; PDF rasterized; no artboards |
| Persian typography | **8.5/10** | orthography checker enforced on all samples; RTL bidi suite 12/12 rendered; 83-family catalog with coverage flags | no kashida justification (browser limits); ZWNJ-cmap caveat on some faces |
| RTL | **8.5/10** | structural validator + rendered stress suite; RTL-first Studio UI; SVG RTL anchor lesson captured | SVG text-anchor RTL semantics only documented for Chromium |
| Font library | **8/10** | 83 families bundled (548+ files), license files shipped, gallery + pairing engine | 17 dataset fonts unbundled/failed (recorded with sources); Arabic-only faces flagged |
| Asset library | **7.5/10** | 281 licensed assets, bilingual tags, license/attribution per asset | Phosphor/IRA missing; hero-patterns license from site statement only; defs-only SVGs insert rasterized |
| Screenshot QA | **8/10** | real-pixel contrast, overlap (ancestor-aware), RTL suite, GUI suite — all real renders | model-in-the-loop inspection can't run in CI; roughened-type sampling noise handled but heuristic |
| Installation | **8/10** | setup.sh one-command; no build step; fully offline | Chromium download size; Windows untested |
| Documentation | **8/10** | EN+FA READMEs, 11 docs, guides for both products, honest LIMITATIONS/QUALITY_AND_GAPS | doc parity is close but not a formal 1:1 audit |

## The weakest parts, stated plainly

1. **P0 — Studio PDF/vector fidelity:** rasterized PDF + fabric-SVG export
   edge cases. Fix: embed PDF via vector text layer from the project JSON
   (v0.2), or expose the agent's Chromium `page.pdf` pipeline for Studio docs.
2. **P1 — Layers UX:** drag-reorder + rename inline; artboard multipage.
3. **P1 — check_svg for all 12 samples:** re-QA the 10 HTML samples through
   the SVG path where applicable; unify reports.
4. **P1 — Agent bridges in CI:** scheduled smoke of minipaint/svgedit bridges.
5. **P2 — Asset gaps:** Phosphor subset, IRA SVGs, hero-patterns license file.
6. **P2 — Latin fonts**: bundle italics are variable-only; static instances
   would help older editors.
7. **P3 — Rulers panning, export dpi dialog, touch editing.**

## What actually failed during the build (kept for honesty)

- jsDelivr **data API** rejected the script UA / rate-limited huge repos →
  switched asset discovery to codeload zips.
- gnu.org/apache.org unreachable in sandbox → SPDX license texts via GitHub raw.
- `fonts.css` regeneration silently restored pre-restructure paths → sample 11
  tofu; fixed the generator, added the check back into QA.
- checker false-positives taught us: transparent backgrounds, inline spans,
  ancestor/child overlaps, RTL static-position spill, logical-inset-on-LTR-
  element semantics — all fixed in code and documented.
- 5 dataset fonts remained un-downloadable (dead/odd links) — recorded only.
