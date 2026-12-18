# Custom Fonts (user-supplied)

You can add any font file to your local install without touching the public
repository. Two paths:

## 1. Drop-and-import (recommended)

```bash
# 1. copy your font files here (git-ignored):
cp ~/Downloads/MyFont.ttf resources/fonts/incoming/

# 2. import (aliases: font:add / font:scan)
python3 agent/scripts/fonts/import_font.py resources/fonts/incoming/MyFont.ttf
#   or the whole folder:
python3 agent/scripts/fonts/import_font.py resources/fonts/incoming/
```

The importer:
- reads family/subfamily, weight, style, variable axes (fvar), Unicode coverage
  (checks پ چ ژ گ ک ی آ ء ،) and glyph count
- detects malformed files (skipped) and duplicates (by sha256 — skipped)
- copies the file to `resources/resources/fonts/local/<family-id>/` (git-ignored, stays local)
- registers it in `resources/resources/fonts/catalog/fonts.yaml` with
  `license_status: USER_SUPPLIED` unless a license text sits next to the file
- never overwrites an existing family file silently

## 2. Other commands

| Command | Effect |
| --- | --- |
| `font:list` → `python3 agent/scripts/fonts/font_list.py --cat local` | list registered fonts |
| `font:validate` → `python3 agent/scripts/fonts/validate_fonts.py` | integrity check |
| `font:preview` → `python3 agent/scripts/fonts/build_specimens.py --family <id>` | render a specimen PNG |
| `font:remove` → `python3 agent/scripts/fonts/remove_font.py --family <id> [--confirm]` | moves files to `resources/resources/fonts/incoming/trash/` — **never deletes originals without confirmation** |

## Rules the system enforces

1. `resources/resources/fonts/local/` and `resources/resources/fonts/incoming/` are git-ignored — a commercial or
   unverified font can never leak into the public repo by accident.
2. Imported fonts render in designs via `fonts.css` regeneration:
   after import run `python3 agent/scripts/fonts/gen_fonts_css.py`.
3. Updating the project never touches `resources/resources/fonts/local/` — your files survive
   `git pull`, rebuilds and re-cataloging.
4. A font is only "installed" when imported AND validated — the agent must not
   claim otherwise.
