# Changelog

## v0.1.0 — 2026-12-18

Initial public release.

- **Agent Skill system**: router `SKILL.md` + 13 specialist skills (graphic
  design, poster, social media, infographic, typography, persian-writing,
  rtl-design, brand-identity, art-direction, image-generation, print-design,
  font-management, design-critique) with AGENTS.md/CLAUDE.md integration guides.
- **Persian font library**: 71 bundled families (OFL/GPL/Apache-verified, 548
  files) discovered automatically from the Awesome-Persian-Fonts dataset,
  google/fonts and official repos; per-family license files + provenance;
  catalog `fonts/catalog/fonts.yaml`; specimen gallery; pairing engine; user
  font importer (font:add / scan / validate / remove).
- **Design engine**: RTL-first HTML template, fonts.css (218 @font-face rules),
  render/export pipeline (PNG 1x/2x/4x, transparent, PDF, exact-size print
  PDFs with bleed), 42-style reference library, brief system, brand profiles.
- **QA tooling**: check_design (real-pixel contrast, overflow, clipping,
  overlap, fonts), check_orthography (ZWNJ, ی/ک, digits, punctuation),
  validate_rtl, rendered 12-case bidi stress suite, visual gate over all
  examples; CI via GitHub Actions.
- **10 finished sample designs** (13 files incl. a 5-slide carousel and an A3
  print PDF) — every one rendered, inspected, fixed and re-verified.
- **Docs**: English + Persian READMEs, RTL guide, visual QA guide, font
  installation & custom font guides, reference analysis, feature origin map.
