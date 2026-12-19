# QA report — 29-desert-lut

```json
{
  "file": "/home/z/my-project/persian-graphic-designer/examples/agent-generated/29-desert-lut/design.html",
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
        "family": "Bebas Neue",
        "weight": "700",
        "status": "loaded"
      },
      {
        "family": "Lalezar",
        "weight": "700",
        "status": "loaded"
      },
      {
        "family": "Markazi Text",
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
        "family": "Markazi Text",
        "width": 129
      },
      {
        "family": "Lalezar",
        "width": 105
      },
      {
        "family": "Bebas Neue",
        "width": 129
      }
    ]
  }
}
```

## orthography
```
orthography: PASS — /home/z/my-project/persian-graphic-designer/examples/agent-generated/29-desert-lut/design.html
  ⚠ CSS letter-spacing 0.3em — confirm it is applied to LATIN text only (it breaks Persian joining)
  ⚠ CSS letter-spacing 0.26em — confirm it is applied to LATIN text only (it breaks Persian joining)
```

## rtl
```
rtl check: PASS — /home/z/my-project/persian-graphic-designer/examples/agent-generated/29-desert-lut/design.html
```
