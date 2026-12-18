# persian-graphic-designer

**A Persian-first professional graphic design system for AI coding agents.**
Give it one Persian sentence and get a genuinely professional, visually
interesting, **editable** design — with correct Persian typography and no
broken RTL. (فارسی: [README.fa.md](README.fa.md))

It is not an image-generation prompt pack. It is a working design system:
a router skill + 13 specialist skills, a 42-style reference library, a
license-verified Persian font catalog (71 families / 548 files), an HTML/SVG
rendering engine with an export pipeline, and a screenshot-driven QA loop
that actually looks at the pixels.

![typography poster](examples/01-typography-poster/screenshot.png)

## What "design" means here

Understand the communication problem → design the visual solution → generate
the artwork → inspect and refine the pixels. The agent fills a design brief,
proposes genuinely different creative directions, writes natural Persian copy
(orthography enforced by code), composes on an RTL-first skeleton, renders
with real fonts, and only calls a design finished after inspecting the actual
screenshot.

| | |
| --- | --- |
| **Cultural poster (A3 print, nastaliq)** | **Reel cover (educational, 1080×1920)** |
| ![cultural](examples/02-cultural-poster/screenshot.png) | ![reel](examples/03-reel-cover/screenshot.png) |
| **Product ad (SVG bottle, no AI text)** | **Scientific infographic (RTL bars)** |
| ![product](examples/04-product-ad/screenshot.png) | ![infographic](examples/05-infographic/screenshot.png) |
| **Event poster A3 (print PDF with bleed)** | **Bilingual poster (bidi islands)** |
| ![event](examples/06-event-poster-a3/screenshot.png) | ![bilingual](examples/07-bilingual-poster/screenshot.png) |
| **Risograph poster (two-ink print simulation)** | **Luxury calligraphy editorial** |
| ![riso](examples/08-risograph-poster/screenshot.png) | ![calligraphy](examples/09-luxury-calligraphy/screenshot.png) |
| **Carousel (5 coordinated slides)** | |
| ![carousel](examples/10-carousel/slide-01.png) | |

All sample content is fictional and labeled «نمونه». Ten designs, zero
invented facts, every one re-rendered and re-verified after fixes (see each
`qa-report.md` for the raw tool output).

## Highlights

- **13 specialist skills** — graphic-design, poster-design, social-media-design,
  infographic-design, typography, persian-writing, rtl-design,
  brand-identity, art-direction, image-generation, print-design,
  font-management, design-critique. Router loads only what a brief needs.
- **Persian font library** — 71 bundled families (OFL/GPL/Apache-verified with
  shipped license files), discovered automatically from the
  [Awesome-Persian-Fonts dataset](https://github.com/alr-rashidi/Awesome-Persian-Fonts),
  google/fonts and official repos; per-file Persian glyph validation; a
  specimen gallery; a pairing engine; and a user-font importer that can never
  leak local/commercial fonts into the repo. Commercial faces (IRANSans,
  IranYekan, Dana…) are recorded as NOT_PERMITTED and stay out.
- **True RTL engine** — `dir="rtl" lang="fa-IR"`, logical CSS properties,
  `<bdi>` islands, rendered 12-case bidi stress suite; lessons baked into
  [docs/RTL_GUIDE.md](docs/RTL_GUIDE.md) (including Chromium's logical-inset
  gotchas found during this build).
- **Persian orthography enforced by code** — ZWNJ, ی/ک, Persian digits and
  punctuation, «٬» thousands separator, per-text-node Latin isolation checks.
- **Honest QA** — `check_design.py` samples contrast from real pixels (seeing
  decorative layers behind text), checks overflow/clipping/overlap/fonts, and
  `qa-report.md` files embed the raw checker output, not paraphrase.
- **Export pipeline** — PNG 1x/2x/4x, transparent PNG, PDF, and exact-size
  print PDFs (A4–A0 with 3 mm bleed and dpi verification). RGB/CMYK honesty:
  an optional ICC conversion is clearly labeled; text-critical CMYK goes to
  professional prepress.
- **Editable sources** — everything ships as HTML/SVG + assets. Text, logos,
  shapes and cards stay separate layers; typography is never baked into
  AI-generated images.

## Quick start

```bash
git clone https://github.com/kiarash65/persian-graphic-designer.git
cd persian-graphic-designer
bash scripts/setup.sh          # deps + Chromium + font validation + smoke render

# render a sample
python3 scripts/render/render_design.py examples/01-typography-poster/design.html \
    --out /tmp/poster.png --scale 2
```

In Claude Code (or any Agent-Skills-compatible runtime, incl. GLM via claude-code-compatible
setups):

```
/persian-poster  یک پوستر A3 برای سمینار هوش مصنوعی با تم مینیمال
```

or simply describe the design in Persian/English — the router skill handles it.

## Repository map

```
SKILL.md  AGENTS.md  CLAUDE.md     ← agent integration (start here)
skills/                            ← 13 specialist skills
engine/                            ← brief, rendering template, fonts.css
references/                        ← 42 style grammars, typography, color, composition
fonts/                             ← open/ (bundled) catalog/ licenses/ specimens/ gallery
scripts/                           ← render, export, validate, fonts, qa tooling
examples/                          ← 10 finished designs + briefs + QA reports
brands/                            ← brand profile system + fictional sample
tests/                             ← unit, fonts, rtl (12 rendered cases), visual, reports
docs/                              ← RTL guide, visual QA, font catalog/installation,
                                     reference analysis, feature origin map, roadmap
.github/workflows/ci.yml           ← CI runs fonts + unit + rtl + visual gates
```

## Tests (all green at v0.1.0)

| Suite | Result |
| --- | --- |
| unit + fonts (pytest) | 21/21 |
| rendered bidi stress cases | 12/12 + visual inspection |
| visual gate over all 15 sample files | 14/14 files (design+orthography+rtl) |
| font catalog validation | all catalog files open, hashes intact, licenses shipped |

CI (`.github/workflows/ci.yml`) runs every gate on push.

## License

- Code, skills, docs: **MIT** — see [LICENSE](LICENSE).
- Fonts: each family keeps its own license (OFL-1.1/GPL/Apache-2.0), shipped
  verbatim under `fonts/licenses/<family>/` with provenance headers.
- Attribution: methodology influences from
  [ali2000hos/persian-writing](https://github.com/ali2000hos/persian-writing) (MIT) and
  [Baghlani/rtl-design](https://github.com/Baghlani/rtl-design) (Apache-2.0)
  are credited in the skills and in
  [docs/FEATURE_ORIGIN_MAP.md](docs/FEATURE_ORIGIN_MAP.md).

## Acknowledgements

The Persian font ecosystem made this possible — rastikerdar (Vazirmatn family
line), aminabedi68 (Estedad, Mikhak), SIL, Google Fonts, SCICT, and the
Awesome-Persian-Fonts / FontBaz maintainers. Research also drew on the design
skill repositories listed in [docs/REFERENCE_ANALYSIS.md](docs/REFERENCE_ANALYSIS.md).
