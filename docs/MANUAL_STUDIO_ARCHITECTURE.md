# Manual Studio Architecture (v3 decision)

## Canvas engine — decision: Fabric.js 5.5.2 (kept), Fabric 6 drafted (P1)

| Option | Verdict |
| --- | --- |
| Fabric 6/7 (ESM) | **Evaluated, migration drafted.** v6 moves SVG loading & image creation to Promises and renames Image→FabricImage; our adapter surface is small (loadSVGFromString, Image.fromURL, groupSVGElements) but rewriting mid-iteration risked the working 18/18 core. A shim exists in git history as evidence; migration is NEXT_ITERATION P1 with a concrete plan. |
| Konva (+react-konva) | Evaluated, rejected: strongest with React; we are not adopting React this iteration; mixing two canvas engines is explicitly disallowed. |
| Fabric 5.5.2 | **Chosen:** stable, UMD, MIT, proven by 18/18 GUI tests; NOT merely because v1 avoided a build step — because the upgrade cost/benefit under this iteration's priorities favors correctness. |

## App framework — decision: vanilla ES modules (no React/Vite)

- Runtime users need **zero Node/npm** (static files + local server); a Vite/React stack adds a build toolchain with no user-facing gain for this iteration.
- Modules: `app.js` (core/state/export), `ui.js` (menus/dialogs/start screen/context menu/rulers/guides), `layers.js` (drag/rename/thumbnails), `imagefx.js` (fabric filter stack, crop, replace), `color.js` (palettes/recents/gradient/eyedropper), `bridges.js` (miniPaint/SVG-Edit adapters), `fonts.js`, `assets.js`, `generators.js` (18 seeded generators).
- i18n: English-only strings centralized in `ui.js`; a Persian UI is a translation pass + dir flip, planned (NEXT_ITERATION).

## External editors

- miniPaint (vendored master, MIT): documented same-origin API (`contentWindow.Layers.insert / get_dimensions / convert_layers_to_canvas`) — adapter + UI status + focus badge.
- SVG-Edit 7.5 dist (MIT): instance probe → `svgCanvas.setSvgString/getSvgString`; round-trip tested; graceful manual fallback status if upstream moves.
