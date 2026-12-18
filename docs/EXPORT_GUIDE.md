# Export Guide

## Manual Studio
- PNG (1x/2x/3x), JPG, WebP — raster, exact canvas x scale (PNG @2x verified 2160x2700 for 1080x1350).
- SVG — editable (text stays `<text>`).
- **PDF: rasterized image page** (jsPDF). Honest: it is NOT vector. A vector-preserving
  PDF pipeline is P1 in NEXT_ITERATION (candidates: Chromium page.pdf via the agent
  renderer for HTML/SVG sources; pdf-lib needs Persian font embedding + bidi work;
  SVG-to-PDFKit rejected as sole route — bidi/filter gaps).
- Optional external: Inkscape CLI (if installed) — documented future engine, not required.
- Colors are RGB. Nothing is labeled CMYK anywhere.

## Agent pipeline
`agent/scripts/render/export_design.py` already produces vector PDF via Chromium
`page.pdf()` for HTML/SVG designs (used by samples), plus print sizes with bleed.

## Project format
`.pgd.json` v2: doc + full fabric JSON (images embedded as data URLs) — round-trip
tested (objects + geometry preserved). Version field enables forward-only migrations.
