# ATTRIBUTION — external sources in this repository

This document lists every piece of this project that is adapted from or built
on external work, with the exact license situation. It complements
`docs/ASSET_LICENSES.md` (fonts and assets) and the per-tool note in
`docs/ADDITIONAL_TOOLS.md`.

## AntiAlgorithm (adaptation, MIT)

`agent/scripts/antialgorithm/` adapts the methodology of
[mankidev/antialgorithm](https://github.com/mankidev/antialgorithm),
MIT License, © 2026 mankidev.

- Relationship per file (what was kept, what was retuned, what was rewritten):
  see `agent/scripts/antialgorithm/ATTRIBUTION.md` — the authoritative
  per-file table (seed, moves/history, rough, check_svg, method marks, skill).
- No verbatim copying: the Python here was written from the documented
  methodology and verified behavior; axis values and content rules are retuned
  for Persian graphic design.
- The MIT notice is preserved in this file and in the repository LICENSE.

## Vendored web tools (Manual Studio)

`manual-studio/vendor/` ships unmodified upstream builds of miniPaint and
SVG-Edit, integrated through `manual-studio/js/bridges.js`. Their licenses and
versions are listed in `docs/ADDITIONAL_TOOLS.md`.

## Fonts and assets

All shipped fonts are open-license (OFL/Apache) with license files included;
the full per-family matrix — including sources that were evaluated but NOT
shipped — lives in `docs/ASSET_LICENSES.md`. The font importer additionally
gates user-supplied files behind an explicit license proof step
(`docs/CUSTOM_FONTS.md`).

## Everything else

The remaining code, posters, designs and documentation are original work
produced for this repository.
