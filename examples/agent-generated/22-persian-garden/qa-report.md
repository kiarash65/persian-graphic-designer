# QA report — 22-persian-garden

```json
{
  "file": "/home/z/my-project/persian-graphic-designer/examples/agent-generated/22-persian-garden/design.html",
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
        "family": "Markazi Text",
        "weight": "700",
        "status": "loaded"
      },
      {
        "family": "Zira Code",
        "weight": "700",
        "status": "loaded"
      },
      {
        "family": "Gulzar",
        "weight": "400",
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
        "family": "Markazi Text",
        "width": 129
      },
      {
        "family": "Gulzar",
        "width": 70
      }
    ]
  }
}
```

## orthography
```
orthography: PASS — /home/z/my-project/persian-graphic-designer/examples/agent-generated/22-persian-garden/design.html
  ⚠ CSS letter-spacing 0.24em — confirm it is applied to LATIN text only (it breaks Persian joining)
  ⚠ CSS letter-spacing 0.2em — confirm it is applied to LATIN text only (it breaks Persian joining)
```

## rtl
```
rtl check: PASS — /home/z/my-project/persian-graphic-designer/examples/agent-generated/22-persian-garden/design.html
```
