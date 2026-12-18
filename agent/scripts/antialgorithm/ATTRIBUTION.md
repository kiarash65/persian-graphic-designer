# ATTRIBUTION — AntiAlgorithm adaptation

This directory adapts the methodology of
[mankidev/antialgorithm](https://github.com/mankidev/antialgorithm),
**MIT License, © 2026 mankidev** (https://github.com/mankidev/antialgorithm).

Per the MIT license, the copyright notice and permission notice are preserved
here and in the repository LICENSE file.

## What was adapted, and how

| Original file | Here | Relationship |
| --- | --- | --- |
| `scripts/seed.py` | `seed.py` | Same methodology and CLI concepts (axes, SystemRandom, last-12 exclusion, clash detection, FIXED_COLOR methods, `--only/--keep/--no-log`). Axis values retuned for Persian design (regional settings use Persian everyday specifics, not imported clichés). Independently written. |
| `scripts/moves.py` + `history.py` | `moves.py`, `history.py` | Same JSONL record shape and pruning concept (300 entries); storage moved from `~/.local/state` to `agent-output/antialgorithm-history.jsonl` so history travels with the project. Independently written. |
| `scripts/rough.py` (934 lines) | `rough.py` (~190 lines) | Same visual methodology (subdivide + gaussian jitter, closed-shape start-jitter reuse, background-rect skip, text shake scaled by font size, skip defs/`data-rough="off"`, same amplitude formula). Simplified implementation: no CSS-cascade engine, no arc→cubic normalization — roughening applies to basic shapes and polyline-converted rects/lines. Documented limitation. |
| `scripts/check.py` | `check_svg.py` | Same check categories (invisible/overflow/too-small/contrast, min-text as % of side). Rendering switched to this project's own Chromium/Playwright stack (so Persian webfonts load), contrast thresholds set to WCAG 3/4.5 instead of the poster-tuned 3. Independently written. |
| `visuals.md` | `agent/references/antialgorithm/METHOD_MARKS.md` | Method-mark taxonomy (4 families) and "interfaces are the default shell" idea referenced; rewritten for Persian graphic design. |
| `SKILL.md` | `agent/skills/antialgorithm/SKILL.md` | The rule, modes, watch-list and text bans follow the original methodology, credited; integrated with this repo's Persian-first workflow and tool paths. |

## No verbatim copying

The Python in this directory was written from the methodology description and
verified behavior of the original — no original source lines were pasted. If
verbatim reuse is ever needed, the original's MIT terms require keeping its
copyright notice with the copied portion.
