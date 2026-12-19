# LIMITATIONS — v3 final report (do not hide what could not be fixed)

## A. Technical failures & fixes

**Fixed this iteration:** tools/ gitignore root-cause (serve.py missing in published copy);
python3/cwd launcher failure; applyZoom never calling setZoom (hit-testing/zoom broken);
tool shortcuts firing during text editing; layer-rebuild swallowing rename; boot-order
TypeError; ui.js startScreen dead call; gallery palette/meta-class/pattern-visibility/
contrast failures (30/30 after 3 QA loops); seed --only isolation + reproducible --seed;
Bezier roughening; font-importer license-signature gate; GitHub Actions removed per brief.

**Still existing:** Studio PDF export remains rasterized (vector PDF = P1); PSD open not
integrated (P2, planned with ag-psd); Fabric 5.5.2 not 6 (migration drafted, P1);
multi-page/artboards deliberately not implemented (stability over checkboxes); layer
reorder lacks insertion indicator; rulers don't track pan offset continuously
(redraw on scroll only); text-on-path not implemented; opentype.js outline conversion
is Latin-only (Persian joining would break — guarded with honest message).

**Dependencies that failed/limited:** data.jsdelivr rejected script UA (assets via
codeload zips); no pwsh in the Linux sandbox (see E); ag-psd/opentype integration
deferred (ADDITIONAL_TOOLS.md).

**Browser compatibility:** developed/verified on Chromium (Playwright). Firefox/Safari
untested; fabric 5 + dialog/ESM usage is broadly standard, but no claims are made.

**Exports still rasterized:** Studio PDF. **Incomplete formats:** PSD (absent), CMYK
(absent by design — RGB honestly labeled), SVG round-trip of exotic filters.

## B. Manual Studio weaknesses

- Layer drag lacks a visual insertion indicator; rename UX is basic inline input.
- Crop is numeric (no interactive crop handles).
- No artboards/multipage; no text-on-path; gradient editor is linear 2-stop only.
- miniPaint/SVG-Edit open as dialogs (not docked panels); iframe keybinding capture
  can surprise (focus badges added to mitigate).
- Touch/mobile: panels hide <760px; editing is desktop-first.
- Autosave is localStorage-only (no crash-recovery UI).

## C. Visual quality (critical)

- Generic-feeling: poster-009 (perfume) and poster-016 (boutique) are competent but
  conventional; they'd need real photography or richer art direction to stand out.
- poster-001 is intentionally sparse — works, but a second visual element would help.
- Studio manual designs prioritize workflow demonstration over art direction.
- Typography: Persian body copy is set conservatively (no kashida justification anywhere);
  display sizes are strong; mixed-direction baselines in bilingual pieces (03) could be tighter.
- Hierarchy: poster-018's index-list rows are intentionally flat; poster-029's slab is heavy.
- Imagery: no photographic imagery exists anywhere (by design — no AI images, no
  bundled photo licenses); product/food scenarios use typographic/abstract treatment
  and do NOT pretend to be photography.
- Small-size readability: gallery posters were QA'd at full scale; social-size
  (thumb-view) legibility checked informally on small previews only.
- Persian font rendering: catalog fonts render correctly (visual gate); Arabic-only
  faces are flagged ⚠ and not used as primary Persian faces; some display faces
  (Lalezar) lack ZWNJ glyph nuance — noted in catalog warnings.
- Redesign candidates: 009 + 016 would benefit most from a full redesign pass (P2).

## D. Font & asset limitations

- Not downloaded (recorded with sources): elham, homa, noqte, mim-bold, fandogh (dead/odd links);
  NOT_PERMITTED commercial: IRANSans, IranYekan, Dana, Yekan Bakh, etc. (catalog license_status).
- Missing weights: several dataset faces ship single weight or woff2-only (see catalog "weights").
- Persian coverage: Arabic-only GF families flagged persian_coverage_warning; ZWNJ-cmap
  caveat on a few display faces (shaping still fine — flagged, not failing).
- Assets not bundled: phosphor (license curation), IRA (PNG-first), undraw/storyset/svgrepo
  (per-item vetting pending). Sources not validated: hero-patterns repo lacks a LICENSE file
  (site states CC BY 4.0 — flagged in ASSET_LICENSES).

## E. Windows compatibility — explicit honesty

| Item | Status |
| --- | --- |
| serve.mjs / serve.py / render pipeline / GUI tests | **Executed on Linux** (real runs, real evidence) |
| Start-Studio.ps1, tools/windows/*.ps1, serve.ps1 | **Syntax-reviewed only — NOT executed** (sandbox has no PowerShell) |
| Tested in Windows PowerShell 5.1 | **NO — not yet** |
| Tested only in PowerShell 7 | NO |
| Tested only on Linux | YES (everything above) |
| Claim | The project is *built for* Windows PS 5.1; it is not yet *proven* there. First `Test-All.ps1` run on Windows is P0. |

## F. Final scorecard (evidence-backed)

| Area | Score | Evidence |
| --- | --- | --- |
| Agent functionality | 8.5/10 | 19 skills, 24+ scripts, AA suite 5/5, all local gates green |
| Agent design quality | 8/10 | 30 gallery posters 30/30 QA + visual inspection of samples; 2 identified as conventional (C §) |
| AntiAlgorithm | 8/10 | seed --only/--seed fixed + tested; Bezier roughening; parity with upstream NOT claimed (ATTRIBUTION.md) |
| Persian Writing | 8.5/10 | orthography enforced across 30 posters + samples; ZWNJ/digits/quotes gates |
| RTL | 8.5/10 | structural validator + 12 rendered bidi cases + SVG RTL anchor lesson |
| Font library | 8/10 | 430 families: 71 open-licensed (license files shipped) + 335 user-supplied collection (PROVENANCE.txt only, EULA not bundled — commercial use needs verification); 5 dead downloads recorded honestly |
| Asset library | 7.5/10 | 281 licensed, bilingual; phosphor/IRA absent; hero license flagged |
| Studio usability | 7.5/10 | 18/18 GUI; menus/dialogs/shortcuts/context menu; crop numeric; layers indicator pending |
| Studio functionality | 8/10 | text EN/FA, shapes, images+filters+crop, gradients, patterns 18, assets, miniPaint, SVG-Edit, exports, save/reopen |
| Raster integration | 8/10 | in-canvas fabric filters + miniPaint round-trip tested; non-destructive originals kept |
| Vector integration | 7/10 | SVG-Edit round-trip + editable SVG export; path tools basic |
| Export quality | 7/10 | PNG/JPG/WebP/SVG verified; PDF rasterized (honest) |
| Windows compatibility | 6/10 | everything built for PS 5.1 but unproven on Windows (E) |
| Installation | 8/10 | Install.ps1 + check-environment + zero-build Studio |
| Local test coverage | 8.5/10 | 21+5 pytest, 12 RTL, 15 visual, 30 poster QA, 18 GUI — all real local runs |
