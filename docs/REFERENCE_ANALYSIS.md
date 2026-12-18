# Reference Analysis

> Researched on 2026-12-18 by fetching each repository's main page and skill
> files (README / SKILL.md / commit listings). Facts below reflect what was
> actually observed at that date, not repository self-descriptions. The two
> research passes inspected 9 design-skill repos and 12 Persian/RTL/font repos.

## A. General design skill repositories

| Repository | What it is | Skill format | Rendering/export | License | Activity | Key limitation |
| --- | --- | --- | --- | --- | --- | --- |
| [ArnavPuri/designskills](https://github.com/ArnavPuri/designskills) | 29 design skills (posters, ads, thumbnails, video), Gemini-image-centric | `skills/<name>/SKILL.md` + per-skill scripts, shared `design-context.md` | AI image gen 2K→8K upscale; CMYK via Pillow | MIT | active (Dec 2026) | Text-in-image needs char-by-char QA; no RTL guidance |
| [howardz27/poster-generator-skill](https://github.com/howardz27/poster-generator-skill) | Text→poster via "32 visual grammar cards" | SKILL.md + 30 style cards + composite script | Image model + pixel-exact overlay compositing | MIT | active (Dec 2026) | Text still rendered by the image model |
| [dabodamjan/poster-maker](https://github.com/dabodamjan/poster-maker) | Claude Code poster maker → editable HTML | CLAUDE.md + slash commands + export.js | Playwright PNG 2x / PDF, true page sizes | MIT | Nov 2026 | Latin-only font stack, no skill packaging |
| [ca-who-codes/ultimate.UIUX.design.skills](https://github.com/ca-who-codes/ultimate.UIUX.design.skills) | "Design Pro" UI + visual/marketing pack (~35 knowledge files) | SKILL.md routing via INDEX (progressive disclosure) | HTML→PNG/PDF/PPTX/MP4 | MIT | Jul 2026, 4 commits | UI-heavy, thin visual track |
| [canva-sdks/canva-skills](https://github.com/canva-sdks/canva-skills) | Official Canva MCP skills | plugin SKILL.mds + scripts | inside Canva editor | Apache-2.0 | very active (Dec 2026) | Hard dependency on Canva account |
| [FrameCoreWorks/static-graphic-design-creator](https://github.com/FrameCoreWorks/static-graphic-design-creator) | Concept/copy/prompt contract skill with 200 "design codes" | `.agents/skills/.../SKILL.md` + references | external image generation only | Apache-2.0 | Sep 2026 | prompt-first, no bundled renderer |
| [ethanweber/posterskill](https://github.com/ethanweber/posterskill) | Paper → interactive HTML conference poster | `.claude/skills/make-poster/SKILL.md` (10 steps) | Playwright whitespace optimization + PDF | none visible | Mar 2026 | academic scope, macOS `sips` dep, unlicensed |
| [MohamedBayan/scientific-poster-skill](https://github.com/MohamedBayan/scientific-poster-skill) | Paper → A0 pptx + lossless PDF | SKILL.md + python-pptx pipeline | LibreOffice render QA, ≥250 dpi enforcement | none visible | single commit (Oct 2026) | one fixed style, heavy deps |
| [charlie947/social-media-skills](https://github.com/charlie947/social-media-skills) | 17 social content skills (5k stars) | `skills/<name>/SKILL.md` + validate-skills.sh | HTML/CSS + browser screenshot | MIT | Oct 2026 | copy-first, Latin-only |

## B. Persian writing / RTL / font repositories

| Repository | What it is | License | What we learned |
| --- | --- | --- | --- |
| [ali2000hos/persian-writing](https://github.com/ali2000hos/persian-writing) | Persian writing & RTL doc skill (460★, v1.4.0) | MIT | register taxonomy (رسمی/محاوره/…)، AI-tell bans (می‌باشد، «در دنیای امروز»), ZWNJ/Yeh/Kaf rules, cleanup scripts (`persian_cleanup.py`, `fa_lint.py`), "RTL means START not RIGHT" in OOXML |
| [Baghlani/rtl-design](https://github.com/Baghlani/rtl-design) | RTL design skill for coding agents | Apache-2.0 | direction-at-root, logical properties, mirroring rules (icons mirror; clocks/media/logos never), bidi islands via `dir="auto"`/`<bdi>`/`isolate`, zero-dependency Python RTL detector with CI exit codes |
| [alr-rashidi/Awesome-Persian-Fonts](https://github.com/alr-rashidi/Awesome-Persian-Fonts) | curated catalog of 83 Persian fonts | MIT (dataset) | machine-readable `data/fonts.json` (family, license, woff2 CDN, download zip, source, variable axes) — became our primary discovery dataset |
| [FontBaz/FontBaz.github.io](https://github.com/FontBaz/FontBaz.github.io) | filter/preview site for APF dataset | open source | fonts keep their original licenses; site fetches APF `fonts.json` — no independent dataset |
| [farsi-fonts/IRFonts](https://github.com/farsi-fonts/IRFonts) | SCICT-standardized set (IRZar, IRTitr, IRNazanin…) | per-font OFL (38 files in `licences/`) | valuable pointer, but many faces duplicate renamed commercial classics — treated with caution, not bundled |
| [dastyar-io/dastkhat-font](https://github.com/dastyar-io/dastkhat-font) | Persian+Latin UI font built on Vazirmatn | OFL-1.1 | bundling candidate via dataset zips |
| [saeed1339/Paya-font](https://github.com/saeed1339/Paya-font) | Persian/Arabic family on DejaVu+Vazir template | OFL-1.1 | TTFs at repo root, low activity |
| [aminabedi68/Estedad](https://github.com/aminabedi68/Estedad) | Persian sans, 9 weights + variable | OFL-1.1 | static TTFs at upstream `resources/fonts/ttf/` on branch `master` (direct downloads) |
| [aminabedi68/Mikhak](https://github.com/aminabedi68/Mikhak) | semi-handwriting Arabic-Latin, 9 weights | OFL-1.1 | same structure; DS1/DS2 dot-style variants |
| [rastikerdar/vazirmatn](https://github.com/rastikerdar/vazirmatn) | the default Persian UI font (3.4k★) | OFL-1.1 (`OFL.txt`) | static TTFs at upstream `resources/fonts/ttf/` |
| font-store (org) | IranNastaliq + X-legacy faces | OFL LICENSE verified in `font-IranNastaliq` | IranNastaliq redistributable under that repo's OFL; XB faces redistributable as the OFL/GPL versions shipped in APF zips (fontiran.com commercial versions must NOT be redistributed) |

## C. Synthesis — what we adopted, redesigned or rejected

**Adopted**
1. HTML/CSS/SVG as the rendering substrate (poster-maker, posterskill,
   social-media-skills, ultimate.UIUX): browsers natively shape Persian and
   handle bidi — the only substrate where Persian typography is reliable.
2. Slot reservation + programmatic compositing (howardz27): artwork from image
   models, text composited by the engine. We hardened it into an iron rule:
   *no Persian text in image models, ever.*
3. Measurement-driven layout QA (posterskill's whitespace loop, MohamedBayan's
   region crops/dpi enforcement) → our `check_design.py` + screenshot-verify
   loop + `--print` dpi checks.
4. Progressive-disclosure skill routing (ultimate.UIUX, canva-skills) → router
   SKILL.md + 13 specialists, loading only what a brief needs.
5. Fact-integrity gates and honest QA states (canva-skills, FrameCoreWorks,
   charlie947) → verbatim ORIGINAL COPY comments, `【placeholder】` markers,
   raw tool output inside every qa-report.md.
6. Brand-context source of truth (designskills) → `brands/*.yaml` schema.
7. APF machine-readable dataset as the discovery backbone (exactly what
   "read the Awesome Persian Fonts dataset" should mean).

**Redesigned**
- The "style card" idea became 42 full style *grammars* (composition, grid,
  typography, color, image treatment, shape language, whitespace, texture,
  use-cases, mistakes) with Persian/RTL notes baked in.
- RTL guidance became a *rendered test suite* (12 stress cases) instead of
  only static rules — Baghlani's "detector is a floor, not coverage" lesson.
- License handling became per-family status classification
  (OPEN_REDISTRIBUTABLE / LOCAL_USE_ONLY / REVIEW_REQUIRED / NOT_PERMITTED)
  rather than trusting a dataset's label alone.

**Rejected**
- Letting an image model render typography (all image-centric repos) —
  guaranteed Persian failure.
- Vendor lock-in (Canva-MCP-only) — our engine is provider-independent and
  runs fully offline.
- Latin-centric defaults (24px floors, `text-align:right`-style "RTL") —
  mirrored composition, Persian digit handling and structural RTL are designed
  in from the first line of the template.
- Trusting repos without licenses (posterskill, MohamedBayan) — attribution
  here is documented, but no code was copied.

## D. Currency check (Dec 2026)

All referenced repos were fetched during this build; version/activity notes
above are from that pass. Integration APIs we depend on are only: Python 3.10+,
fontTools, Pillow, Playwright/Chromium, jsDelivr + raw.githubusercontent CDN
URLs, and the GitHub REST API at publish time — all verified live during this
build (font downloads, screenshot renders, publish).
