# Installation

## Requirements

- Python 3.10+ (3.12 tested) with `pip`
- Playwright + Chromium (for rendering, QA and screenshots)
- ~250 MB disk (fonts + Chromium)

No LLM API keys, no paid services, no Docker. The rendering engine and every
validator run fully offline.

## One command

```bash
git clone https://github.com/kiarash65/persian-graphic-designer.git
cd persian-graphic-designer
bash agent/scripts/setup.sh
```

The script: installs Python deps → installs Chromium → regenerates
`agent/engine/rendering/fonts.css` → validates the font catalog → builds the
specimen gallery → smoke-renders one sample.

## Claude Code

Copy the skills (project-local recommended):

```bash
mkdir -p .claude/skills
cp -r persian-graphic-designer/skills/* .claude/skills/
cp persian-graphic-designer/SKILL.md .claude/skills/persian-graphic-designer/SKILL.md
```

Slash commands (`/persian-poster`, `/design-review`, …) map to the sub-skills
listed in `SKILL.md`; natural language works too — the router detects design
type and loads only the relevant specialists.

## GLM (claude-code-compatible runtimes)

Same skill files, same layout — no source changes:

1. Point the runtime's skill directory at this repo (or copy `skills/`).
2. Give the model: file read/write, shell, and Playwright/Chromium.
3. The engine scripts are model-agnostic; they never call an LLM API.

> Honest compatibility note: the skill format follows the Agent Skills
> convention and every script here was executed and tested in this build
> (see `tests/agent/reports/`, CHANGELOG). Which LLM your runtime pairs with the
> skills is outside the engine by design.

## Verify

```bash
python3 agent/scripts/fonts/font_list.py --cat display        # 30+ display families
python3 agent/scripts/render/render_design.py examples/01-typography-poster/design.html --out /tmp/poster.png
python3 -m pytest tests/unit tests/fonts -q             # 21 tests
python3 tests/visual/run_visual_checks.py               # 14/14
```

## Troubleshooting

| Symptom | Fix |
| --- | --- |
| `playwright` not installed | `pip install playwright && python -m playwright install chromium` |
| Chromium system deps missing (Linux) | `python -m playwright install-deps chromium` |
| Fonts render as tofu | run `gen_fonts_css.py`; check the design's `<link>` to `agent/engine/rendering/fonts.css` |
| Network blocked during font re-download | fonts are already bundled; discovery is only needed for NEW families |
