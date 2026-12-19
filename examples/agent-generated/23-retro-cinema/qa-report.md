# QA report — 23-retro-cinema

```json
{
  "file": "/home/z/my-project/persian-graphic-designer/examples/agent-generated/23-retro-cinema/design.html",
  "canvas": [
    1080,
    1350
  ],
  "pass": true,
  "defects": [],
  "details": {
    "overflow": [],
    "clipped": [],
    "overlaps": [],
    "contrast": [],
    "fonts": [
      {
        "family": "Vazirmatn",
        "weight": "400",
        "status": "loaded"
      },
      {
        "family": "Zira Code",
        "weight": "700",
        "status": "loaded"
      },
      {
        "family": "B Titr",
        "weight": "400",
        "status": "loaded"
      },
      {
        "family": "B Lotus",
        "weight": "700",
        "status": "loaded"
      },
      {
        "family": "Vazirmatn",
        "weight": "700",
        "status": "loaded"
      }
    ],
    "persianProbe": [
      {
        "family": "Vazirmatn",
        "width": 109
      },
      {
        "family": "Zira Code",
        "width": 150
      },
      {
        "family": "B Lotus",
        "width": 129
      },
      {
        "family": "B Titr",
        "width": 116
      }
    ]
  }
}
```

## orthography
```
orthography: PASS — /home/z/my-project/persian-graphic-designer/examples/agent-generated/23-retro-cinema/design.html
  ⚠ Latin digits after Persian text ('ل 35') → consider ل ۳۵
  ⚠ CSS letter-spacing 0.2em — confirm it is applied to LATIN text only (it breaks Persian joining)
  ⚠ CSS letter-spacing 0.18em — confirm it is applied to LATIN text only (it breaks Persian joining)
```

## rtl
```
rtl check: PASS — /home/z/my-project/persian-graphic-designer/examples/agent-generated/23-retro-cinema/design.html
```
