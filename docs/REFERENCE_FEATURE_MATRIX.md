# Reference Feature Matrix

What we took from each reference repo into which product. ✅ adopted · 🔶 adapted/redesigned · ❌ rejected (reason). Full per-repo analysis: REFERENCE_ANALYSIS.md.

| Reference | License | Feature | Agent | Studio | Note |
| --- | --- | --- | --- | --- | --- |
| ArnavPuri/designskills | MIT | shared design-context (brand) | 🔶 brands/*.yaml | — | YAML schema + fictional sample |
| ArnavPuri/designskills | MIT | CMYK via Pillow | 🔶 cmyk_prepress.py | — | honest RGB/CMYK labeling |
| howardz27/poster-generator-skill | MIT | style cards | 🔶 42 style grammars | — | 10-field grammar + Persian notes |
| howardz27/poster-generator-skill | MIT | slot reservation (no text in AI art) | ✅ iron rule | — | hardened to "never" |
| dabodamjan/poster-maker | MIT | HTML→Playwright→PNG/PDF | ✅ render/export pipeline | ✅ canvas export | true page sizes |
| ca-who-codes/ultimate.UIUX | MIT | progressive-disclosure routing | ✅ router SKILL.md | — | 19 skills |
| canva-sdks/canva-skills | Apache-2.0 | fact-integrity gates | ✅ verbatim copy + 【…】 | — | — |
| canva-sdks/canva-skills | Apache-2.0 | vendor lock-in | ❌ | ❌ | provider-independent by design |
| FrameCoreWorks/static-graphic-design-creator | Apache-2.0 | content classification, concept lock | ✅ brief template | — | required/optional/decorative/unknown |
| ethanweber/posterskill | (none) | measurement QA loop (whitespace) | 🔶 check_design metrics | — | + pixel-sampled contrast; no code copied (unlicensed) |
| MohamedBayan/scientific-poster-skill | (none) | dpi floor, region crops | 🔶 --print dpi check | — | no code copied (unlicensed) |
| charlie947/social-media-skills | MIT | skill validation script idea | 🔶 CI qa gates | ✅ responsive layout | — |
| mankidev/antialgorithm | MIT | seed/moves/history JSONL | 🔶 agent/scripts/antialgorithm | — | retuned axes, repo-local history (ATTRIBUTION.md) |
| mankidev/antialgorithm | MIT | SVG roughening methodology | 🔶 rough.py (compact) | — | simplified, documented |
| mankidev/antialgorithm | MIT | SVG text/contrast checking | 🔶 check_svg.py | — | Chromium renderer + WCAG thresholds |
| ali2000hos/persian-writing | MIT | orthography rules, registers, AI-tell bans | ✅ check_orthography + skill | — | adapted to design copy |
| Baghlani/rtl-design | Apache-2.0 | direction-at-root, logical props, bidi islands | ✅ rtl-design skill + validate_rtl | ✅ RTL-first UI | + 12 rendered bidi cases |
| alr-rashidi/Awesome-Persian-Fonts | MIT | fonts.json discovery dataset | ✅ primary font source | ✅ font manager | license-gated bundling |
| viliusle/miniPaint | MIT | raster editing app | 🔶 vendored + bridge | ✅ vendored iframe editor | contentWindow.Layers API |
| SVG-Edit/svgedit | MIT | vector editing app | 🔶 vendored + bridge | ✅ vendored iframe editor | setSvgString/getSvgString |
| fabricjs/fabric.js | MIT | interactive canvas engine | — | ✅ main canvas | v5.5.2 last UMD (documented) |
| GraphiteEditor/Graphite | GPL-3.0 | nondestructive/node concepts | ❌ not a dependency | 🔶 roadmap (v0.2) | inspiration only; alpha-stage |
| ira-design/flowbite/openpeeps/opendoodles/humaaans | MIT/CC0/CC BY | illustration library | ✅ asset library | ✅ asset library | per-asset license metadata |
| tabler/lucide/phosphor/feather/openmoji | MIT/ISC/CC BY-SA | icon sets | ✅ asset library | ✅ asset library | curated subsets |
| ratpi-studio/pattern-generator, patternfills, heropatterns, textures | MIT/CC BY | pattern generation | ✅ generate_pattern.py (13 types) | ✅ 13 JS generators | seeds reproducible via data-pattern |

Phosphor icons: investigated, **not bundled** (CC OFL-variant terms differ per
version) — recorded here honestly; a curation pass can add a licensed subset.
