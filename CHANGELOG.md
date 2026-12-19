# Changelog

## v0.3.0 — Manual Studio v2: 23-plate template library and a faster workflow

- **Template library rebuilt**: 23 ready-made Persian plates in 5 categories —
  posters (11: the 8 showcase styles + sale/lecture/sport), social square posts
  (4: quote, product, tip, announcement), story/reels (3: sale countdown,
  podcast, event-day), business cards (2: classic 9×5cm, modern dark) and
  web banners (3: YouTube thumbnail, hero banner, LinkedIn cover). Each plate
  sets its own document size and lands as fully editable fabric layers.
- **Templates dialog v2**: category chips (۶ chips), live search, and REAL
  thumbnails — every card is rendered from the template objects on an offscreen
  canvas, not a mockup. Click anywhere on a card to load it.
- **UX upgrades**: edge/center snapping with live red snap guides (zoom-aware
  tolerance), internal clipboard (Ctrl+C/X/V) alongside Ctrl+D duplicate,
  8 new shortcuts (Ctrl+0 fit, Ctrl+1 100%, +/- zoom, Ctrl+]/[ layer order),
  quick-align buttons in the context bar, object counter in the status bar,
  a dedicated «قالب‌های آماده» tool in the side rail and a پرونده-menu entry,
  business-card (9×5cm 300dpi) and LinkedIn-cover document presets.
- **Docs**: MANUAL_STUDIO_GUIDE gained a templates/snap/clipboard section;
  bilingual README studio bullets updated to the 23-plate library.
- **QA**: full GUI suite still 21/21 with zero console errors; a dedicated
  probe verifies the dialog (6 chips, 23 cards, 23 live thumbs), category
  filtering, and that new-category templates set the right document size
  (card 1050×600 with 9 objects, story 1080×1920 with 17 objects).

## v0.2.0 — showcase gallery, ready-made templates, and the canvas fix

- **Fixed the canvas-invisibility root cause**: one CSS line
  (`.canvas-wrap canvas { background:#fff }`) painted fabric's UPPER
  (interaction) canvas opaque white — the model, layers and exports were
  always correct while users saw a blank sheet. Proven with a pixel probe;
  Studio is now visibly usable (CI screenshots show real content).
- **Manual Studio — ready-made Persian templates**: a «قالب‌های آماده» dialog
  with 8 real poster styles (brutalist / neon girih / luxury nastaliq /
  memphis pop / editorial / isometric / gradient / riso) inserted as fully
  editable fabric layers from repo fonts + repo pattern SVGs.
- **Agent — 8 new showcase samples** (13–20), each rendered by the repo
  engine and passing design/orthography/RTL validators; procedural pattern
  SVGs with data-pattern provenance and per-sample brief.md.
- **QA hardening**: poster_qa now live-checks every agent example
  (48/48), visual gate 23/23, Studio GUI 21/21 with zero console errors.
- **Font collection**: 430 families / 1,076 files — 71 license-verified
  OFL/GPL/Apache families + 335 collection families shipping PROVENANCE.txt.
- **Docs**: bilingual README rebuilt with a showcase gallery; dedicated
  examples/GALLERY.md page; FINAL_RELEASE_REPORT.md tracks PRs #1–#3.

## v0.1.0 — two-product baseline

Rebuilt per the two-product brief. Supersedes the earlier agent-only draft tag.

### Product A — AI Graphic Design Agent (agent/)
- 19 specialist skills (13 core + antialgorithm, svg-design, illustration,
  pattern-design, raster-editing, vector-editing), router SKILL.md,
  AGENTS.md/CLAUDE.md, five-question consultation, /anti-algorithm command.
- AntiAlgorithm engine adapted from mankidev/antialgorithm (MIT, credited):
  seed/moves/history JSONL, SVG roughening, Chromium-based SVG checking.
- 83-family font catalog (71 Persian-capable + 12 Latin companions), 281
  licensed assets with fa/en metadata, 42 style grammars, render/export/QA
  tooling, 12 sample designs (incl. pattern + AA posters) with raw-output QA.

### Product B — Manual Studio (manual-studio/)
- Offline non-AI editor: fabric@5.5.2 canvas, Persian text (direction rtl),
  83-font manager, shapes/arrow/star/polygon/freehand, images+drag-drop,
  layers panel, properties, align, undo/redo, .pgd.json project format,
  exports (PNG/JPG/WebP/SVG/PDF), fa/en asset library, 13 pattern generators,
  rulers/guides/bleed/snap, vendored miniPaint + SVG-Edit (same-origin APIs).

### Shared
- resources/: fonts + assets + metadata; tools/: serve.py, build_fonts_json.py.

### Verification
- pytest 21/21 · RTL bidi suite 12/12 · visual gate 14/14 · Studio GUI 15/15
  (0 console errors) · font catalog validation PASS.
- Honest baseline: docs/LIMITATIONS.md + docs/QUALITY_AND_GAPS.md.
