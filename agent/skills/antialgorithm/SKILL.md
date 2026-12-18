---
name: antialgorithm
description: AntiAlgorithm engine — steers designs away from the first, most average choice (generic AI look, default layouts, cliché palettes). Modes OFF/BALANCED/FULL. Use for any creative decision the user wants made less predictable, or when they ask for /anti-algorithm, ضدالگوریتم, something original and specific instead of generic.
license: MIT (adapted from mankidev/antialgorithm © 2026 mankidev — notices preserved)
---

# AntiAlgorithm

Methodology adapted from [mankidev/antialgorithm](https://github.com/mankidev/antialgorithm)
(MIT, © 2026 mankidev). Scripts are a documented adaptation — see
`agent/scripts/antialgorithm/ATTRIBUTION.md`.

## The rule (one sentence)

Name the obvious first choice ("the default here is X"), then **avoid X unless
the project's actual context demands it** — and justify the alternative in one
sentence built from a project fact. Never merely invert a cliché (dark-vs-bright
is the second-most-obvious answer).

## Modes

| Mode | Meaning |
| --- | --- |
| OFF | user wants the standard, professional solution — no interference |
| BALANCED | avoid the default where it doesn't serve the message; keep function first |
| FULL | aggressive originality; every axis rolled and justified |

The user's explicit requirements ALWAYS win over the mode.

## Workflow (for visual work)

1. Read `agent/references/antialgorithm/METHOD_MARKS.md` before any visual work.
2. Check recent moves so you don't repeat yourself (the escape that becomes a default):
   ```bash
   python3 agent/scripts/antialgorithm/moves.py show
   ```
3. Roll a seed when the brief is thin, or to challenge your first instinct:
   ```bash
   python3 agent/scripts/antialgorithm/seed.py visual [--only layout] [--keep "color=muted lapis + gold"]
   ```
   Axes: method (hand-and-print / screen-and-machine / camera-and-science / material-and-light),
   color, layout, type, anchor, setting, region (Persian everyday specifics — a bakery at
   closing time, a bus stop with a torn schedule — never tourist clichés).
4. If the SVG treatment justifies it (hand/print methods only — never clean CAD,
   charts or glossy renders), roughen:
   ```bash
   python3 agent/scripts/antialgorithm/rough.py design.svg design-rough.svg --amount 1 --seed 42
   ```
5. Check the SVG (renders via Chromium with the real Persian fonts, writes
   full + small screenshots, then checks overflow / too-small / contrast):
   ```bash
   python3 agent/scripts/antialgorithm/check_svg.py design-rough.svg --width 1080
   ```
6. **Read both rendered PNGs with vision.** The script is a floor, not the verdict.
7. Record your move:
   ```bash
   python3 agent/scripts/antialgorithm/moves.py add "poster: thermal-receipt method, itemized price rhythm"
   ```

## Watch-list — escapes that became defaults (never repeat silently)

analog/printed look to seem "not-AI" · reused riso paper texture · cream/beige
grounds as automatic choice · stock naming (sea/tide/salt) · fake-precise dates
· imported frames (tables, maps, forms) · corner number labels with dry fine-print
jokes · the quiet small-town ending.

## Text rules (from the original, kept)

No interchangeable prose. Concrete detail, plain words, true-but-unexpected
angles. Banned: offers to revise, unrequested bold headers, emoji feature
lists, closing CTAs, hype questions, mirrored slogan pairs, rule-of-three
habits, named emotions instead of details, bow-tie endings. Write what a real
person in this situation would write — shorter, fact-based.
