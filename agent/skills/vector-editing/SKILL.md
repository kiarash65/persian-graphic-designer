---
name: vector-editing
description: Vector editing with real tools — direct SVG manipulation (vector_edit.py) and the vendored SVG-Edit 7 editor. Load for /vector-editing, deep path surgery, SVG import/export flows, recoloring compositions.
license: MIT
---

# Vector Editing

## Direct manipulation (deterministic)

```bash
python3 agent/scripts/svg/vector_edit.py in.svg out.svg \
    --translate 120,0 --scale 1.2 --rotate -4 --recolor "#1B4D3E" \
    --replace-text "متن قبلی=متن جدید" --insert pattern.svg \
    --viewbox 0,0,1080,1350
```

Chainable ops; keep every text element editable (no outlining unless the user
asks for print-safety outlines).

## SVG-Edit 7 (vendored, offline)

The repo ships SVG-Edit's official dist at `manual-studio/vendor/svgedit/editor/`
(MIT). Same-origin embedding is the documented integration; the editor exposes
`setSvgString` / `getSvgString` inside its instance. The Studio opens it in a
frame for interactive path editing and round-trips SVG strings — and the agent
can drive the same flow with Playwright when it needs the editor's own
path-editing pipeline. **If the frame API changes upstream, report it honestly**
(see `docs/LIMITATIONS.md` for the current verified state).

## Pipeline discipline

1. `svg_tools.py validate` before editing (well-formed, no scripts/handlers).
2. Edit → `svg_tools.py optimize --precision 1` → `check_svg.py` render.
3. Read the render; verify Persian text still shapes correctly after transforms
   (transforms on `<text>` are fine; matrix-flipping breaks joining — avoid
   negative-determinant scales on text).
4. Keep layer groups named (`<g id="headline">`) — the user continues editing
   in the Manual Studio.
