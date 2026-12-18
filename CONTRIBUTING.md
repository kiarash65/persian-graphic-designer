# Contributing to persian-graphic-designer

Language: contributions are welcome in Persian or English (documentation should
keep both when it changes user-facing behavior).

## Setup

```bash
git clone https://github.com/kiarash65/persian-graphic-designer.git
cd persian-graphic-designer
bash scripts/setup.sh
python -m pytest tests/agent/unit tests/agent/fonts -q
python tests/agent/visual/run_visual_checks.py
```

## Ground rules

1. **Font licenses are non-negotiable.** New bundled fonts must be under a
   verified open license (OFL/GPL/Apache) with the license text shipped in
   `fonts/licenses/<family>/`. Never commit anything to `fonts/local/` or
   `fonts/incoming/`. Commercial faces (IRANSans, IranYekan, Dana, …) stay out.
2. **Never invent Persian facts.** Sample content is fictional and labeled
   «نمونه». User-supplied copy is kept verbatim (ORIGINAL COPY comment).
3. **RTL is structural.** Use `dir="rtl" lang="fa-IR"`, logical CSS properties,
   `<bdi>` islands for Latin tokens. Run `scripts/validate/validate_rtl.py`.
4. **Designs ship with real QA.** Every design change re-renders screenshots
   and updates `qa-report.md` — the checks' raw output is the report.
5. **Persian text is never baked into AI images.** Typography is real text.

## Adding a style

Add an entry to `scripts/build_styles.py` (authored content: composition,
grid, typography, color, image treatment, shape, space, texture, uses,
mistakes) and run `python3 scripts/build_styles.py`. Update `INDEX.md` is automatic.

## Adding fonts

Use the discovery pipeline (`scripts/fonts/discover_and_download.py` reads the
Awesome-Persian-Fonts dataset) or import user fonts via
`scripts/fonts/import_font.py` (stays local). Run `validate_fonts.py` after.

## Tests

- `tests/agent/unit` — checker logic, assets, pairing
- `tests/agent/fonts` — catalog integrity, coverage, licenses
- `tests/agent/rtl` — 12 rendered bidi stress cases + contact sheet
- `tests/agent/visual` — full QA gate over every example design

CI runs all of them on every push (`.github/workflows/ci.yml`).
