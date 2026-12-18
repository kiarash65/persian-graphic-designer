---
name: illustration
description: Illustration and asset usage — the curated library (icons, illustrations, patterns) with license/attribution data, plus generating original SVG illustrations. Load for /illustration, artwork needs, character/object scenes, or when choosing from the asset library.
license: MIT
---

# Illustration & Asset Library

## The curated library (offline, license-cleared)

`resources/assets/` — every asset has name/category/bilingual tags/license/
attribution in `resources/metadata/assets.json`. Search it (fa/en):

```bash
python3 - <<'PY'
import json
db = json.load(open('resources/metadata/assets.json'))['assets']
q = 'گل'.lower()
for a in db:
    if q in json.dumps(a, ensure_ascii=False).lower():
        print(a['file'], '|', a['license'], '|', a['attribution'])
PY
```

| Source | Category | License | Attribution duty |
| --- | --- | --- | --- |
| Tabler Icons | icons | MIT | keep notice in LICENSES doc |
| Lucide | icons | ISC | same |
| Feather | icons | MIT | same |
| OpenMoji | icons/emoji | CC BY-SA 4.0 | attribution + share-alike note for derivative art |
| Open Doodles | illustrations | CC0 | none |
| Humaaans | illustrations | CC BY 4.0 | credit Pablo Stanley in delivery |
| Flowbite | illustrations | MIT | keep notice |
| PatternFills / Hero Patterns | patterns | MIT / CC BY 4.0 | credit per delivery |

**Rules:** never claim an asset is your own drawing; CC BY assets get visible
credit on request-bearing deliverables (e.g. «تصویرسازی: Humaaans (CC BY 4.0)»);
CC BY-SA derivatives must state the share-alike obligation; assets with
unclear licenses don't enter the repo.

## Drawing original SVG illustrations

- Build characters/objects from primitive geometry first (sketch with
  `<circle>/<rect>/<path>` groups), then refine curves; keep every part a
  named group so the user can recolor.
- Flat two-tone + one accent beats fake gradients; method marks
  (`agent/references/antialgorithm/METHOD_MARKS.md`) give it a real finish.
- Persian context objects (samovar, taxi panel, bread, tulip, tile motif) —
  draw from the brief's facts, not stock stereotype.
- Validate + render: `svg_tools.py validate` → `check_svg.py --width 1080` →
  **read the PNG**.

## Compositing into designs

Insert illustration as `<img>`/`<g>` layer in the HTML design; typography
stays real text. Recolor via `vector_edit.py --recolor` to match the palette.
