# LIMITATIONS — honest, first-iteration baseline

What does NOT work or only partially works. Read together with
QUALITY_AND_GAPS.md (scorecard + backlog).

## A. Technical limitations

- **Fabric 5.5.2, not 6/7**: v6+ ships no UMD bundle; a no-build static app
  can't take the ESM-only line without a build step or import map. Chosen and
  documented; upgrade path = vendored ESM + import map.
- **Studio PDF export is rasterized** (jsPDF embeds a canvas bitmap). Vector
  PDF stays an agent-pipeline capability. Studio output is RGB and is never
  labeled CMYK; the optional ICC prepress script rasterizes as well.
- **Studio SVG export** covers fabric objects; exotic effects (some filters,
  blend modes) may not round-trip pixel-perfectly.
- **SVG-Edit integration** is same-origin iframe + instance probing
  (`svgEditor.svgCanvas.setSvgString/getSvgString` — verified working in v7.5
  here). Upstream has no stable public embedding API; if it moves, the modal
  degrades to manual SVG copy/paste (status message in the UI says so).
- **miniPaint integration** depends on its internal globals
  (`window.Layers.insert/convert_layers_to_canvas`) — documented upstream but
  not a stable contract; pinned to the vendored copy.
- **PatternFills/Hero-Pattern SVGs** are defs-only — inserted into the canvas
  as rasterized images (fallback), not editable vectors.
- **Rulers** don't account for scroll panning (they track zoom only, v1).
- **Phosphor icons** not bundled (license variant needs a curation pass).
- **IRA Design illustrations** not bundled this release (PNG-first archive).
- **WebGL software fallback** warning appears on some hosts for fabric
  (cosmetic; canvas still works).
- **No tests for touch/mobile editing** — responsive layout hides panels under
  680px; editing is desktop-first.

## B. Agent limitations

- The agent's own vision inspection is performed by the model reading PNGs —
  in CI there is no model in the loop, so CI runs the *scripted* gates only.
- `minipaint_bridge.py` was verified once in this build (GUI test flow) but is
  not part of CI (needs the server + headless effects timing).
- AntiAlgorithm `rough.py` is a simplified adaptation: no CSS-cascade engine,
  no arc→cubic normalization (original is 934 lines). Text shake is coarse.
- GLM/Claude compatibility is documented and the format is the Agent Skills
  standard, but **no in-sandbox Claude/GLM session executed the skill
  end-to-end here** — the samples were produced by this build's own agent loop.
- Five-question consultation is defined in the skill but not exercised by
  automated tests (needs a live model).

## C. Graphic design quality issues (self-critique)

- Sample 01 (v1 carry-over): bottom CTA/footer rhythm is tight; works, but a
  bolder scale step would help.
- Sample 05 infographic: bar-chart labels rely on the grid; at 50% zoom the
  smallest labels get dense.
- Sample 12 AA poster: the top frame is an intentional empty void — in low-ink
  print it may read as unfinished to some viewers.
- The 10 v1 samples were QA'd in the previous pass; only samples 11-12 went
  through the NEW check_svg pipeline — a full re-QA of all 12 with check_svg
  is backlog.
- No AI-generated artwork is used anywhere (by design), so photographic
  scenarios are represented with vector/CSS stand-ins — product ads look
  illustrative rather than photographic.

## D. Manual Studio limitations

- No skew/rotate multi-handle UX beyond fabric controls + numeric inputs.
- Layers panel reorders via buttons (not drag).
- No artboards/multi-page; one document per project file.
- Text on-path, kerning pairs, paragraph styles: not implemented.
- miniPaint/SVG-Edit are full apps in iframes — deep keybinding conflicts with
  the host page are possible (dialogs trap most).
- Export PDF/JPG quality presets are fixed (0.94, 2x) — no custom dpi dialog.

## E. Font & asset limitations

- Fonts recorded but NOT bundled (redistribution unestablished): tanha,
  vazir-code, koodak, nahid, roya, iranian-sans/serif, xm-yekan (BVL), plus
  LOCAL_USE_ONLY downloads that failed at build time (elham, homa, noqte,
  mim-bold, fandogh) and NOT_PERMITTED commercial faces (IRANSans, IranYekan,
  Dana, Yekan Bakh). **Exact list with sources: resources/fonts/catalog/
  fonts.yaml → entries with license_status ≠ OPEN_REDISTRIBUTABLE.** Supply
  files manually via `resources/fonts/incoming/` + import_font.py.
- Some dataset fonts ship a single weight or woff2-only (weights column in the
  catalog shows gaps).
- Arabic-only GF families (Almarai, Cairo, Changa, …) are Persian-⚠ flagged —
  usable but not primary Persian faces.
- 10 dataset fonts failed zip/woff2 download at build time (URL-encoding and
  dead links); fill_gaps.py recovered 5, five remain recorded-only.

## F. Improvement backlog

See QUALITY_AND_GAPS.md (P0–P3 with evidence and proposed fixes).
