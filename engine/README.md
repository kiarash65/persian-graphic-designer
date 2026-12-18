# Engine module map

The "engine" is deliberately thin: it is documentation + templates + the
runnable tooling under `scripts/`. There is no framework to import — the agent
reads the references, copies the templates, and runs the scripts.

| Path | Role |
| --- | --- |
| `engine/brief/BRIEF_TEMPLATE.md` | the design brief the agent fills before any visual work |
| `engine/rendering/TEMPLATE.html` | RTL-first design skeleton (tokens, bidi islands, safe areas, export hooks) |
| `engine/rendering/fonts.css` | generated `@font-face` for all 71 bundled families (via `scripts/fonts/gen_fonts_css.py`) |
| `scripts/render/` | `render_design.py` (screenshot/PDF), `export_design.py` (PNG 1x/2x/4x, transparent, print PDFs) |
| `scripts/validate/` | `check_design.py`, `check_orthography.py`, `validate_rtl.py` |
| `scripts/fonts/` | discovery, import, validate, pairing, specimens, catalog maintenance |
| `scripts/export/` | optional CMYK prepress conversion |
| `scripts/qa/` | contact sheets |

Adding a module? Keep this map honest — if it isn't runnable or loadable by an
agent, it doesn't belong here.
