# Agent Guide (Product A)

## Install (Claude Code)

```bash
mkdir -p .claude/skills
cp -r persian-graphic-designer/agent/skills/* .claude/skills/
cp persian-graphic-designer/agent/SKILL.md .claude/skills/persian-graphic-designer/SKILL.md
bash agent/scripts/setup.sh
```

## Install (GLM in a claude-code-compatible runtime)

Same skill files, same layout — point the runtime's skill directory at
`agent/`. The engine scripts never call an LLM API; GLM only needs file
read/write, shell, and Playwright/Chromium.

## Invoke

Slash commands: `/poster` `/persian-poster` `/graphic-design` `/instagram-post`
`/reel-cover` `/carousel` `/infographic` `/anti-algorithm` `/font-manager`
`/design-review`. Natural language works too — Persian or English.

## The five-question consultation

Only when the user asks for questions. Fixed first question («می‌خواهی پوستر
برخلاف الگوریتم‌ها و انتخاب‌های معمول طراحی شود؟» with ۳ گزینه) → sets the
AntiAlgorithm mode → FOUR dynamic questions chosen for THIS brief → then the
full workflow. Never a second questionnaire.

## What the agent can actually execute (verified in this build)

| Capability | Command |
| --- | --- |
| render + screenshot | `python3 agent/scripts/render/render_design.py …` |
| exports (PNG scales/transparent/PDF/print) | `agent/scripts/render/export_design.py` |
| design QA (pixels, overlap, fonts) | `agent/scripts/validate/check_design.py` |
| Persian orthography | `agent/scripts/validate/check_orthography.py` |
| structural RTL | `agent/scripts/validate/validate_rtl.py` |
| fonts list/add/validate/pairing/gallery | `agent/scripts/fonts/*` |
| pattern generation (13 types, seeded) | `agent/scripts/patterns/generate_pattern.py` |
| SVG sanitize/validate/optimize | `agent/scripts/svg/svg_tools.py` |
| SVG transform/recolor/text | `agent/scripts/svg/vector_edit.py` |
| raster ops (Pillow) | `agent/scripts/raster/raster_edit.py` |
| miniPaint round-trip (headless) | `agent/scripts/raster/minipaint_bridge.py` |
| AntiAlgorithm seed/moves/rough/check | `agent/scripts/antialgorithm/*` |

Outputs live in `agent-output/<design-name>/` (git-ignored except samples in
`examples/agent-generated/`).
