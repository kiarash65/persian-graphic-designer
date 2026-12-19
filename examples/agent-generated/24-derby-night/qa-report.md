# QA report — 24-derby-night

```json
{
  "file": "/home/z/my-project/persian-graphic-designer/examples/agent-generated/24-derby-night/design.html",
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
        "weight": "700",
        "status": "loaded"
      },
      {
        "family": "Zira Code",
        "weight": "700",
        "status": "loaded"
      },
      {
        "family": "Estedad",
        "weight": "900",
        "status": "loaded"
      },
      {
        "family": "Lalezar",
        "weight": "700",
        "status": "loaded"
      },
      {
        "family": "Vazirmatn",
        "weight": "900",
        "status": "loaded"
      }
    ],
    "persianProbe": [
      {
        "family": "Vazirmatn",
        "width": 129
      },
      {
        "family": "Estedad",
        "width": 129
      },
      {
        "family": "Zira Code",
        "width": 150
      },
      {
        "family": "Lalezar",
        "width": 105
      }
    ]
  }
}
```

## orthography
```
orthography: PASS — /home/z/my-project/persian-graphic-designer/examples/agent-generated/24-derby-night/design.html
  ⚠ Latin digits after Persian text ('ر 3') → consider ر ۳
  ⚠ CSS letter-spacing 0.22em — confirm it is applied to LATIN text only (it breaks Persian joining)
  ⚠ CSS letter-spacing 0.2em — confirm it is applied to LATIN text only (it breaks Persian joining)
```

## rtl
```
rtl check: PASS — /home/z/my-project/persian-graphic-designer/examples/agent-generated/24-derby-night/design.html
```
