# persian-graphic-designer

**Two independent products, one open-source repo** (فارسی: [README.fa.md](README.fa.md)):

- **Product A — AI Graphic Design Agent**: a Persian-first Agent Skill system (19 skills, 42 style grammars, AntiAlgorithm engine, license-verified Persian font catalog, screenshot-driven QA) for Claude Code and GLM-compatible runtimes.
- **Product B — Manual Studio**: a standalone, offline, **non-AI** browser graphic editor — canvas, layers, Persian typography, asset library, pattern generators, vendored miniPaint + SVG-Edit. No LLM, no API keys, no telemetry. Ever.

The two products share only non-AI resources (fonts, assets, metadata) and never connect to each other.

| Agent (Product A) | Studio (Product B) |
| --- | --- |
| ![agent](examples/agent-generated/01-typography-poster/screenshot.png) | ![studio](tests/manual-studio/screenshots/06-project-reopened.png) |
| AntiAlgorithm poster: ![aa](examples/agent-generated/12-antialgorithm-poster/screenshot.png) | Studio at work — real Playwright capture |

## Agent (Product A)

Understand the communication problem → design the visual solution → generate
editable HTML/SVG → inspect the actual screenshot → refine. Hard rules: never
put Persian text inside AI images; never invent facts (`【…】` placeholders);
structural RTL; orthography enforced by code; QA reports embed raw tool output.

- **19 specialist skills** (poster, social, infographic, persian-writing, rtl-design, typography, brand, art-direction, antialgorithm, svg-design, illustration, pattern-design, raster-editing, vector-editing, print, fonts, critique, image-generation, core).
- **83-font catalog** (71 Persian-capable + 12 Latin companions) — OFL/GPL/Apache verified, license files shipped, per-file Persian coverage validation, gallery, pairing engine, user-font importer.
- **AntiAlgorithm** (adapted from mankidev/antialgorithm, MIT — see ATTRIBUTION): seeds, move history, handmade roughening, SVG text/contrast checking. Modes OFF/BALANCED/FULL.
- **12 finished samples** in `examples/agent-generated/` — incl. a procedural pattern poster and a full-pipeline AntiAlgorithm poster — each with brief + QA report of raw outputs.

```bash
bash agent/scripts/setup.sh
python3 agent/scripts/render/render_design.py examples/agent-generated/01-typography-poster/design.html --out /tmp/poster.png --scale 2
```

Install into Claude Code / GLM: see `docs/AGENT_GUIDE.md`. Commands: `/poster` `/persian-poster` `/anti-algorithm` `/font-manager` `/design-review` …
When the user asks for questions first, exactly five — first one fixed:
«می‌خواهی پوستر برخلاف الگوریتم‌ها و انتخاب‌های معمول طراحی شود؟»

## Manual Studio (Product B)

```bash
python3 tools/serve.py    # → http://127.0.0.1:8077/manual-studio/
```

Canvas editing (fabric.js), Persian text with direction control and the shared font catalog, shapes, image import/drag-drop, layers, properties, align, undo/redo, project save/open (`.pgd.json`), exports (PNG 1x/2x/3x, JPG, WebP, editable SVG, PDF), searchable fa/en asset library (281 licensed assets), 13 seeded pattern generators, and vendored **miniPaint** (raster round-trip) + **SVG-Edit** (vector) editors. Works fully offline. Guide: `docs/MANUAL_STUDIO_GUIDE.md`.

## Tests (v0.1.0, all green)

| Suite | Result |
| --- | --- |
| pytest (unit+fonts) | 21/21 |
| rendered RTL bidi stress cases | 12/12 + visual inspection |
| visual gate over agent samples | 14/14 files |
| Studio GUI (Playwright) | 15/15 steps, 0 console errors |
| font catalog validation | PASS |

## Docs

ARCHITECTURE · IMPLEMENTATION_PLAN · REFERENCE_ANALYSIS · REFERENCE_FEATURE_MATRIX · REFERENCE_LICENSES · ASSET_LICENSES · AGENT_GUIDE · MANUAL_STUDIO_GUIDE · PERSIAN_WRITING · RTL_GUIDE · VISUAL_QA · SCREENSHOT_TESTING · FONT_CATALOG · FONT_INSTALLATION · CUSTOM_FONTS · INSTALLATION · ROADMAP · **LIMITATIONS** · **QUALITY_AND_GAPS** (honest baseline)

## Licenses

Code/skills/docs: MIT. Fonts and assets keep their own licenses (OFL/GPL/Apache/CC), shipped verbatim — see `docs/REFERENCE_LICENSES.md` and `docs/ASSET_LICENSES.md`. Commercial faces (IRANSans, IranYekan, Dana…) are recorded NOT_PERMITTED and never bundled.
