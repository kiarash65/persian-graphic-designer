# ADDITIONAL_TOOLS — integrated / referenced / rejected (v3)

| Tool | License | Status | Notes |
| --- | --- | --- | --- |
| viliusle/miniPaint | MIT | **integrated** (vendored, adapter + GUI round-trip test) | pinned copy; documented same-origin API |
| SVG-Edit/svgedit 7.5 | MIT | **integrated** (vendored dist, adapter + round-trip test) | instance probing documented; manual fallback status |
| fabricjs/fabric.js 5.5.2 | MIT | **integrated** (canvas engine) | v6 migration drafted, P1 |
| Hopding/pdf-lib | MIT | evaluated, not integrated | still rasterizes via canvas; pdf-lib needs embedded TTFs for Persian — bidi/complex shaping is the blocker; documented in EXPORT_GUIDE |
| alafr/SVG-to-PDFKit | MIT | rejected for now | known gaps in bidi/filters — brief forbids a sole-PDF route without a Persian typography test |
| Agamnentzar/ag-psd | MIT | evaluated, **not integrated this iteration** (P2) | PSD open (layers→raster) is feasible; needs a fixture PSD + careful warnings; backlog item with plan |
| opentypejs/opentype.js | MIT | evaluated, partial use | outline conversion implemented ONLY for Latin text (Persian would break joining — honest limitation in imagefx.outlineText) |
| paper.js | MIT | evaluated, rejected | second canvas architecture disallowed for one feature |
| svgdotjs/svg.js | MIT | evaluated, rejected | fabric covers current manipulation needs |
| penpot | (MPL) | reference only | UI/layer-panel inspiration; no code |
| photopea | proprietary | reference only | UX inspiration; no code use |
| Inkscape | GPL | optional external exporter (documented, not required) | Windows detection planned in EXPORT_GUIDE |
| konva | MIT | evaluated, rejected | see architecture doc |
| tabler-icons | MIT | **integrated** (UI icons + asset library) | real SVG icons, no emoji toolbar |
| phosphor/core | varied | not bundled | license curation pending (carried from v2) |
| ira-design | MIT | not bundled | PNG-first distribution; roadmap |
| undraw/storyset/svgrepo/iconify/reshot/super tiny icons | varied | investigated, not bundled | redistribution terms vary per item — only license-verified subsets may enter; backlog lists exact candidates |
| bilalmlkdev/blobmaker, motif.js, textures, geopatterns, svelte-svg-patterns | MIT/varied | superseded by our own 18 seeded generators | same capability, fewer dependencies |
