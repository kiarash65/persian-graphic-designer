# Feature Origin Map

Every major feature of persian-graphic-designer, mapped to its inspiration.
Nothing was copied verbatim; where an idea comes from another project it is
credited here and in the skill files. Licenses of referenced projects were
checked during research (see REFERENCE_ANALYSIS.md).

| Feature | In this repo | Inspiration / original | What changed |
| --- | --- | --- | --- |
| Router skill + progressive disclosure | `SKILL.md`, `skills/*` | ca-who-codes/ultimate.UIUX (INDEX routing), canva-sdks | Persian-first routing table, Persian request terms |
| Design-brief-first workflow | `engine/brief/BRIEF_TEMPLATE.md` | FrameCoreWorks (Core Concept Lock, content classification) | required/optional/decorative/unknown classification; `【…】` placeholders |
| 42-style grammar library | `references/styles/*.md` | howardz27 (style cards), ArnavPuri | full 10-field grammar per style + Persian notes + combination rules |
| Iron rule: no Persian text in AI images | `skills/image-generation`, `SKILL.md` | howardz27 (slot reservation), ArnavPuri QA lesson | hardened from "QA text carefully" to "never" |
| HTML/SVG rendering substrate | `agent/engine/rendering/TEMPLATE.html` | dabodamjan/poster-maker, ethanweber/posterskill | RTL-first skeleton, `data-size` hooks, repo-local fonts.css |
| Screenshot-verify-refine loop | `agent/scripts/render/render_design.py`, `skills/design-critique` | posterskill (Playwright loop), poster-maker | mandatory vision inspection + before/after screenshots |
| Real-pixel contrast + overlap QA | `agent/scripts/validate/check_design.py` | posterskill (measurement QA), MohamedBayan (region QA, dpi floor) | pixel-sampled contrast incl. decorative layers; ancestor-aware overlap |
| Persian orthography checker | `agent/scripts/validate/check_orthography.py` | ali2000hos/persian-writing (`fa_lint.py` concept) | design-copy focus: ZWNJ, ی/ک, digits, punctuation, thousands separator «٬», shared «!» codepoint |
| Register/tone + anti-AI-tell rules | `skills/persian-writing` | ali2000hos/persian-writing (register taxonomy) | adapted to graphic copy (headlines, CTA) |
| RTL structural principles | `skills/rtl-design` | Baghlani/rtl-design | + rendered 12-case stress suite (`tests/rtl/render_rtl_cases.py`) |
| Bidi islands (`<bdi>`, isolate) | template + rtl-design skill | Baghlani/rtl-design, W3C/i18n practice | enforced by `validate_rtl.py` per-text-node scan |
| Font discovery from APF dataset | `agent/scripts/fonts/discover_and_download.py` | alr-rashidi/Awesome-Persian-Fonts `data/fonts.json` | license-gated bundling, fontTools validation, Persian coverage check, dedupe by sha256 |
| Full static weights (Vazirmatn/Estedad/Mikhak) | same script (DIRECT list) | official repos (rastikerdar, aminabedi68) | branch/path fixes verified live (master, fonts/ttf) |
| Per-family license shipping | `resources/resources/fonts/licenses/**`, `fill_license_texts.py` | OFL/Google Fonts practice | canonical SPDX texts + provenance headers for dataset zips lacking license files |
| Font catalog schema | `resources/resources/fonts/catalog/fonts.yaml` | APF metadata, google/fonts METADATA | + coverage results, hashes, license_status classes |
| Specimen gallery | `resources/resources/fonts/specimens/gallery.html` | FontBaz preview site, google/fonts specimens | same test strings for all families, filter UI, license badges |
| Pairing engine | `agent/scripts/fonts/pairing.py` | typography practice (no direct source) | category-distance scoring + Persian-coverage compatibility |
| User font import workflow | `agent/scripts/fonts/import_font.py` (font:add) | brief requirement | USER_SUPPLIED status, trash-not-delete removal, git-ignored local dir |
| Brand profiles | `brands/*.yaml` | ArnavPuri design-context | YAML schema + contrast-verified pairs + sample marked fictional |
| Print pipeline (bleed, marks, sizes) | `skills/print-design`, `export_design.py --print` | poster-maker (true page sizes), MohamedBayan (dpi report) | mm→px tables with 3 mm bleed, RGB/CMYK honesty + optional ICC conversion |
| Visual style honesty (RGB vs CMYK) | `skills/print-design`, `cmyk_prepress.py` | designskills (Pillow CMYK) | clearly-labeled conversion; recommends pro prepress for text |
| Fact-integrity (verbatim copy, placeholders) | SKILL.md hard rules | canva-skills (verify offers/dates), FrameCoreWorks | ORIGINAL COPY comment convention |
| 10 diverse finished samples | `examples/**` | (no single source; brief requirement) | each with brief, QA report with raw tool output, screenshots |
| CI | `.github/workflows/ci.yml` | charlie947 validate-skills.sh idea | full rendered-QA pipeline in GitHub Actions |

## What is original here

- The **Persian-first integration** of all of the above (mirrored composition
  rules, Persian metrics, digit/punctuation orthography in design copy).
- The **pixel-sampled contrast check** that sees decorative layers behind text.
- The **license-status classification** of the whole Persian font ecosystem
  (bundled vs local-only vs forbidden) and honest recording of it.
- The **sample QA reports** generated from the tools' actual outputs.
