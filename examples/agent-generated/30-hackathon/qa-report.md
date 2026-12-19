# QA report — 30-hackathon

```json
{
  "file": "/home/z/my-project/persian-graphic-designer/examples/agent-generated/30-hackathon/design.html",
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
      }
    ]
  }
}
```

## orthography
```
orthography: PASS — /home/z/my-project/persian-graphic-designer/examples/agent-generated/30-hackathon/design.html
  ⚠ Latin digits after Persian text ('ز 09') → consider ز ۰۹
  ⚠ Latin digits after Persian text ('ه 10') → consider ه ۱۰
  ⚠ Latin digits after Persian text ('ن 14') → consider ن ۱۴
  ⚠ Latin digits after Persian text ('د 18') → consider د ۱۸
  ⚠ Latin digits after Persian text ('ه 48') → consider ه ۴۸
  ⚠ CSS letter-spacing 0.22em — confirm it is applied to LATIN text only (it breaks Persian joining)
  ⚠ CSS letter-spacing 0.2em — confirm it is applied to LATIN text only (it breaks Persian joining)
```

## rtl
```
rtl check: PASS — /home/z/my-project/persian-graphic-designer/examples/agent-generated/30-hackathon/design.html
```
