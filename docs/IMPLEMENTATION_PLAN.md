# Implementation Plan — milestones and their actual state (v0.1.0)

| Milestone | Scope | State |
| --- | --- | --- |
| M1 Research & architecture | antialgorithm deep-dive, miniPaint/SVG-Edit/fabric feasibility, asset licensing; two-product boundary | ✅ done (docs/REFERENCE_ANALYSIS.md, REFERENCE_LICENSES.md, ARCHITECTURE.md) |
| M2 Shared resources | font discovery (83 families incl. 12 Latin companions), 281 licensed assets with fa/en metadata | ✅ done |
| M3 Agent core | router + 19 skills, Persian writing, RTL suite, AntiAlgorithm engine, SVG/pattern/raster/vector tools, screenshot QA | ✅ done — agent produces and checks real posters |
| M4 Manual Studio MVP | canvas, Persian text, shapes, images, layers, move/resize, undo, save/open, SVG/PNG export | ✅ done (15/15 Playwright steps) |
| M5 Advanced Studio | asset library (fa/en), 13 pattern generators, miniPaint + SVG-Edit vendored integration, rulers/guides/bleed/snap, PDF export | ✅ done at first-iteration depth (see LIMITATIONS for gaps) |
| M6 Agent quality | 12 sample designs incl. pattern poster + AntiAlgorithm poster, each with brief + QA report | ✅ done (10 carried from v1 pass + 2 new) |
| M7 GUI testing | Playwright drives the real Studio: presets, text, shapes, move, properties, undo, assets, patterns, miniPaint round-trip, SVG-Edit, exports, project round-trip | ✅ 15/15 steps, 0 console errors |
| M8 Publication | docs, license validation, secret scan, tests, release v0.1.0 | ✅ (this release) |

## v0.2 backlog (in priority order)

P1 — Studio: drag-reorder in layers panel; per-object font-size scaling UX;
SVG-Edit deeper path tools; artboard multipage.
P1 — Agent: kashida-aware justification research; chart builder (RTL SVG data
charts with code-verified numbers).
P2 — Studio: node-based procedural composition (Graphite-inspired); more
pattern types; cloud-free PWA packaging.
P2 — Agent: more image-provider adapters; per-face specimen screenshots in CI.
