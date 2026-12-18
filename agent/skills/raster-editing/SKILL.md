---
name: raster-editing
description: Raster image editing for design workflows — the Pillow toolchain and the vendored miniPaint editor (real browser automation). Load when a design needs image crops, filters, color/contrast correction, masks, borders, or when /raster-editing is invoked.
license: MIT
---

# Raster Editing

## Direct tool (deterministic ops — the default)

```bash
python3 agent/scripts/raster/raster_edit.py in.png out.png \
    --resize 1080,1350 --brightness 1.08 --contrast 1.05 --saturation 0.9 \
    --crop 100,100,900,1200 --rotate 2 --flip h --blur 2 --sharpness 1.2 \
    --grayscale --sepia --invert --border 24,#FFE8C4 --round 40
```

Ops chain in that order; every applied op is printed. Use for: aspect-fit
crops for canvas slots, duotone-ish corrections, print-size upsampling checks,
round-corner masks, branded borders.

## miniPaint (the real editor — the agent runs it, not the user)

The repo vendors miniPaint (MIT) at `manual-studio/vendor/minipaint/`. The
bridge opens it headlessly, inserts the image through the documented
same-origin API (`contentWindow.Layers.insert(...)`), applies in-editor
effects, and exports via `Layers.convert_layers_to_canvas`:

```bash
# 1. serve the repo root once (same-origin requirement)
python3 agent/scripts/raster/minipaint_bridge.py serve &     # http://127.0.0.1:8077

# 2. round-trip the image through the actual editor
python3 agent/scripts/raster/minipaint_bridge.py edit photo.jpg photo-edited.png --brightness 1.15
```

Use the miniPaint path when the task involves the editor's layered pipeline
(insert → filter → composite) or when verifying the Studio integration; use
raster_edit.py for plain deterministic transforms. **Honesty rule:** if the
bridge fails (server down, API changed), say so and fall back to raster_edit.py
— never claim an miniPaint edit happened without its output file.

## QA

After any raster change, view the output at 100% + 25% (over-sharpening,
banding, clipped highlights are the usual failures), then embed into the
design and run the normal design QA loop.
