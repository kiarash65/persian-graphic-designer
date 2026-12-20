# AGENTS.md — Agent Integration Guide

This repository is a portable **Agent Skill** package. It works with Claude
Code, GLM models running in a Claude Code-compatible environment, and any other
agent that can read markdown skill files and run Python scripts. The design
engine never calls an LLM API directly — it only needs: Python 3.10+, Playwright
(or any Chromium), and the fonts shipped in this repo.

## Repository layout

```
SKILL.md                  ← main skill (router): read this first
agent/skills/                   ← 14 specialist skills, each with its own SKILL.md
engine/                   ← brief, composition, typography, rendering, export,
                            quality, brand modules (documentation + templates)
references/               ← style library (42 styles), typography, RTL,
                            composition, color, print, engagement & marketing references
fonts/                    ← bundled (license-verified) + local/incoming fonts,
                            catalog, licenses, specimens gallery
scripts/                  ← runnable tooling (render, export, validate, fonts, qa)
examples/                 ← 38 finished sample designs with QA reports
brands/                   ← brand profile system + sample profile
tests/                    ← unit, rtl, fonts, visual tests + screenshots/reports
docs/                     ← full documentation (EN + FA)
```

## Installing for Claude Code

1. `git clone https://github.com/kiarash65/persian-graphic-designer.git`
2. Copy the skills into your skills directory (project-local recommended):
   ```bash
   mkdir -p .claude/skills
   cp -r persian-graphic-designer/agent/skills/* .claude/agent/skills/
   cp persian-graphic-designer/SKILL.md .claude/agent/skills/persian-graphic-designer/SKILL.md
   ```
3. One-command setup of dependencies and font validation:
   ```bash
   cd persian-graphic-designer && bash agent/scripts/setup.sh
   ```
4. Invoke: `/persian-graphic-designer یک پوستر A3 برای سمینار هوش مصنوعی` — or
   simply describe the design in any language; the router skill loads the
   specialists it needs.

## Installing for GLM (claude-code-compatible)

GLM configured through a Claude Code-compatible runtime uses the **same skill
format** — no source changes needed:

1. Point the runtime's skill directory at this repo (or copy `agent/skills/` as above).
2. Ensure GLM has: file read/write, shell execution, and (for screenshots) a
   Chromium via Playwright.
3. The engine scripts are model-agnostic (`agent/scripts/render/render_design.py` …);
   they never depend on the model provider.
4. Natural-language invocation works even without slash-command support:
   "با اسکیل persian-graphic-designer یک کاور ریلز ۱۰۸۰×۱۹۲۰ بساز".

> Compatibility note: the skill format and scripts follow the Agent Skills
> convention and were tested in this repository's CI with Playwright
> rendering. Provider-specific behaviour (which LLM you run) is outside the
> engine by design — see `docs/INSTALLATION.md`.

## Other agents

Any agent that can (a) read SKILL.md files, (b) run Python, and (c) capture a
screenshot can use this project. The minimum integration is: give the agent
`SKILL.md` + `agent/skills/` + `scripts/`, and keep the repo layout intact (scripts
resolve paths relative to the repo root).

## Agent behaviour contract

When working inside this repo, agents must:

- Follow `SKILL.md` workflow order: clarify → brief → direction → copy →
  typography → build → render → inspect → refine → export → honest review.
- Clarify the mandate first when the request is ambiguous
  (`references/engagement/CLARIFY_PROTOCOL.md`) — including the
  creative-freedom question — and close every delivery with the honest
  «کم دارد / اضافه دارد / تصمیم‌های حدسی» review.
- Never put Persian text into AI image generation; typography is always real
  text in HTML/SVG.
- Preserve user-provided facts verbatim; mark unknowns `【…】`.
- Run `agent/scripts/validate/check_orthography.py` and `check_design.py` before
  claiming a design is finished, and visually inspect the screenshot.
- Respect font licenses: only `resources/fonts/open/**` files are redistributable;
  `resources/fonts/local/` and `resources/fonts/incoming/` are git-ignored user space.
- Keep every generated design's source under version control (editable HTML).
