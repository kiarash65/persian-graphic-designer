# QA report — 28-grand-bazaar

```json
{
  "file": "/home/z/my-project/persian-graphic-designer/examples/agent-generated/28-grand-bazaar/design.html",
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
        "family": "B Titr",
        "weight": "700",
        "status": "loaded"
      },
      {
        "family": "B Lotus",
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
orthography: PASS — /home/z/my-project/persian-graphic-designer/examples/agent-generated/28-grand-bazaar/design.html
  ⚠ CSS letter-spacing 0.22em — confirm it is applied to LATIN text only (it breaks Persian joining)
  ⚠ CSS letter-spacing 0.2em — confirm it is applied to LATIN text only (it breaks Persian joining)
```

## rtl
```
rtl check: PASS — /home/z/my-project/persian-graphic-designer/examples/agent-generated/28-grand-bazaar/design.html
```
