# Font Installation

## What ships with the repo

Nothing needs installing: designs load fonts via `agent/engine/rendering/fonts.css`
(218 `@font-face` rules pointing into `resources/resources/fonts/open/**`). Chromium picks them up
straight from the repo — no system font installation required.

## Regenerating the CSS

After adding/removing bundled families:

```bash
python3 agent/scripts/fonts/gen_fonts_css.py     # rewrites agent/engine/rendering/fonts.css
```

## Optional: install into the OS (for Inkscape/Figma-CLI etc.)

- **Linux**: copy `resources/fonts/open/<cat>/<id>/*.ttf` to `~/.local/share/fonts/` and
  run `fc-cache -f`.
- **macOS**: open the TTFs in Font Book, or copy to `~/Library/Fonts/`.
- **Windows**: right-click → Install, or copy to `%LOCALAPPDATA%\Microsoft\Windows\Fonts`.

The repo itself never depends on this step.

## Rebuilding the catalog

```bash
python3 agent/scripts/fonts/discover_and_download.py   # reads APF dataset + google/fonts + official repos
python3 agent/scripts/fonts/fill_gaps.py               # GF fallbacks + URL-encoding fixes
python3 agent/scripts/fonts/recheck_coverage.py        # Persian coverage minus ZWNJ-in-cmap caveat
python3 agent/scripts/fonts/remove_non_persian_variants.py  # drops variants like AmiriQuran lacking Persian glyphs
python3 agent/scripts/fonts/cleanup_unreferenced.py    # removes on-disk files not in the catalog
python3 agent/scripts/fonts/validate_fonts.py          # integrity gate (CI runs this)
python3 agent/scripts/fonts/fill_license_texts.py      # ships canonical license text where zips lacked it
```

## What the pipeline verifies per family

- fontTools can open every file; glyph counts sane
- Persian glyph coverage (پ چ ژ گ ک ی آ ء ،) — ZWNJ tracked separately since
  browsers insert it contextually (Lalezar/Blaka lack it in cmap yet render fine)
- weights (OS/2 + filename), variable axes (fvar), italics
- sha256 per file, family/subfamily names, designer/copyright strings
- license: dataset label + shipped license files; statuses:
  OPEN_REDISTRIBUTABLE / USER_SUPPLIED / LOCAL_USE_ONLY / REVIEW_REQUIRED /
  NOT_PERMITTED

## Adding your own fonts

See `docs/CUSTOM_FONTS.md` — drop into `resources/resources/fonts/incoming/` and run
`agent/scripts/fonts/import_font.py` (never commit `resources/resources/fonts/local/`).
