# Architecture

Two independent products + shared non-AI resources. **No live connection
between them.** The Manual Studio never calls the Agent; the Agent never
requires the Studio.

```
persian-graphic-designer/
├── agent/            PRODUCT A — AI graphic design agent (Agent Skills)
│   ├── SKILL.md      router skill (+ AGENTS.md, CLAUDE.md integration)
│   ├── skills/       19 specialist skills (13 core + antialgorithm,
│   │                 svg-design, illustration, pattern-design,
│   │                 raster-editing, vector-editing)
│   ├── references/   42 style grammars, typography, RTL, composition,
│   │                 antialgorithm method marks
│   ├── engine/       brief template, RTL-first HTML template, fonts.css (233 rules)
│   └── scripts/      runnable tooling (render/export/validate/fonts/svg/
│                     patterns/raster/antialgorithm/qa) — all model-agnostic
├── manual-studio/    PRODUCT B — standalone browser editor (NO AI, offline)
│   ├── index.html + css/ + js/   vanilla ES modules + fabric@5.5.2 (vendored)
│   ├── vendor/       fabric, jsPDF, miniPaint (MIT), SVG-Edit 7 (MIT)
│   └── package.json  scripts only; zero npm dependencies, zero build step
├── resources/        SHARED non-AI packages
│   ├── fonts/        open/ (430 families) catalog/ licenses/ specimens/
│   ├── assets/       icons/ illustrations/ patterns/ (281 files, licensed)
│   └── metadata/     fonts.json, assets.json (bilingual tags, licenses)
├── tools/            serve.py (static server), build_fonts_json.py
├── docs/             this documentation set
├── examples/         agent-generated/ (12 designs) + manual-created/
├── tests/            agent/ (pytest+RTL+visual) · manual-studio/ (Playwright GUI)
└── .github/workflows/ci.yml
```

## Data flow

- **Agent**: reads SKILL.md → loads only needed skills → writes HTML/SVG under
  `agent-output/<name>/` → renders via Playwright/Chromium → validators
  (check_design / check_orthography / validate_rtl / check_svg) → screenshots
  inspected by the model → fixes → exports. LLM provider is irrelevant to the
  engine; scripts never call an AI API.
- **Studio**: browser opens `manual-studio/index.html` (serve repo root for
  same-origin) → fabric.js canvas → all editing local; assets/fonts read from
  `/resources/**`; deep raster/vector edits go through iframe `contentWindow`
  APIs of the vendored miniPaint / SVG-Edit (documented upstream integration;
  no postMessage needed). Exports never leave the machine.

## Key invariants

1. Persian typography is always real text (HTML/SVG), never AI-image pixels.
2. Fonts under `resources/fonts/open/**` only — license file shipped per family.
3. `resources/fonts/local|incoming` are git-ignored user space.
4. Both products run fully offline after clone (server + vendored deps).
5. Every agent deliverable ships: source + render config + screenshots + QA
   report with raw tool output.
