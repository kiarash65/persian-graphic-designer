# NEXT_ITERATION — prioritized backlog (description / priority / component / evidence / repro / fix / complexity)

## P0
1. Windows first-run validation - launchers/tests never executed on real PS 5.1 in this sandbox (no pwsh). Component: tools/windows/*. Repro: run Test-All.ps1 on Windows 11. Fix: patch PS 5.1 quirks that surface. Complexity: Small-Medium.

## P1
2. Vector PDF for the Studio - export currently rasterizes (EXPORT_GUIDE evidence). Repro: Export > PDF. Fix: render project to HTML/SVG then Chromium page.pdf via a local CLI helper reusing the agent renderer; add "PDF (vector)" to the Export dialog. Complexity: Medium.
3. Fabric 6 migration - drafted shim; async SVG/image APIs (MANUAL_STUDIO_ARCHITECTURE.md). Complexity: Medium.
4. PSD open - ag-psd vendoring + layers-to-raster import + explicit unsupported-feature warnings (text/adjustment/blends/modes). Do not claim full compatibility. Complexity: Medium.
5. Persian UI - i18n layer exists in ui.js; translation + dir flip. Complexity: Medium.
6. Multi-page/artboards - single-page kept deliberately stable this iteration. Complexity: Large.
7. Re-QA samples 1-12 (examples/agent-generated) through check_svg for unified evidence. Complexity: Small.

## P2
8. Layer drag UX polish (insert indicator, nested groups). 9. Asset expansion (undraw/storyset/svgrepo per-item licensed subsets; phosphor curation). 10. opentype.js Persian shaping investigation (harfbuzz-wasm) or keep Latin-only outlines. 11. More generators (voronoi, fractal). 12. Preferences persistence.

## P3
13. Touch/mobile editing. 14. Ruler panning refinements. 15. Export dpi dialog.
