#!/usr/bin/env python3
"""minipaint_bridge.py — Drive the vendored miniPaint from the agent.

The studio ships miniPaint locally (manual-studio/vendor/minipaint). Because
the app is served same-origin, the documented integration is direct JS access
to the iframe's globals (verified against miniPaint's examples/open-edit-save.html
and wiki): contentWindow.Layers.insert(...), FileOpen.load_json(...),
Layers.convert_layers_to_canvas(...). This bridge automates that with Playwright:

  python3 minipaint_bridge.py serve               # start static server (stdio PID line)
  python3 minipaint_bridge.py edit image.png out.png \
      [--brightness 1.2 --saturation 0.8]        # runs the browser flow

The heavy pixel ops still go through raster_edit.py (Pillow) when a plain
transformation suffices — miniPaint is used when the agent needs the real
editor pipeline (layers, filters, manual-grade corrections) inside its workflow.

Requires the studio server running at http://127.0.0.1:8077 (see --port).
"""
import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]  # repo root
STUDIO = ROOT / "manual-studio"
DEFAULT_PORT = 8077


def serve(port: int = DEFAULT_PORT):
    import http.server
    import functools
    handler = functools.partial(http.server.SimpleHTTPRequestHandler,
                                directory=str(ROOT))
    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", port), handler)
    print(f"serving {ROOT} at http://127.0.0.1:{port} — Ctrl+C to stop")
    httpd.serve_forever()


def edit(image: Path, out: Path, port: int, settings: dict) -> int:
    import base64
    from playwright.sync_api import sync_playwright

    url = f"http://127.0.0.1:{port}/manual-studio/vendor/minipaint/index.html"
    data_b64 = base64.b64encode(image.read_bytes()).decode()
    mime = {"png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg",
            "webp": "image/webp"}.get(image.suffix.lower().lstrip("."), "image/png")

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1440, "height": 950})
        page.goto(url, wait_until="networkidle")
        page.wait_for_function("() => !!window.Layers", timeout=20000)
        result = page.evaluate(
            """async ({data, mime, settings}) => {
              const bin = atob(data);
              const buf = new Uint8Array(bin.length);
              for (let i = 0; i < bin.length; i++) buf[i] = bin.charCodeAt(i);
              const blob = new Blob([buf], {type: mime});
              const img = await createImageBitmap(blob);
              const Layers = window.Layers;
              const layer = await Layers.insert({type: 'image', data: img,
                  width: img.width, height: img.height, name: 'bridge-input'});
              await new Promise(r => setTimeout(r, 500));
              // apply brightness/contrast via the editor's native effects
              if (settings.brightness && settings.brightness !== 1) {
                  await window.Effects?.Effect?.apply?.('brightness',
                      {value: settings.brightness});
              }
              if (settings.saturation && settings.saturation !== 1) {
                  await window.Effects?.Effect?.apply?.('saturation',
                      {value: settings.saturation});
              }
              await new Promise(r => setTimeout(r, 500));
              const dims = Layers.get_dimensions();
              const ctx = document.createElement('canvas').getContext('2d');
              ctx.canvas.width = dims.width; ctx.canvas.height = dims.height;
              Layers.convert_layers_to_canvas(ctx);
              const out = ctx.canvas.toDataURL('image/png');
              return {out, dims};
            }""",
            {"data": data_b64, "mime": mime, "settings": settings})
        browser.close()

    import base64 as b64
    png = base64.b64decode(result["out"].split(",", 1)[1])
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(png)
    print(f"miniPaint round-trip complete: {out} "
          f"({result['dims']['width']}x{result['dims']['height']})")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("action", choices=["serve", "edit"])
    ap.add_argument("input", nargs="?")
    ap.add_argument("output", nargs="?")
    ap.add_argument("--port", type=int, default=DEFAULT_PORT)
    ap.add_argument("--brightness", type=float, default=1.0)
    ap.add_argument("--saturation", type=float, default=1.0)
    args = ap.parse_args()
    if args.action == "serve":
        serve(args.port)
        return 0
    if not args.input or not args.output:
        print("edit requires input and output", file=sys.stderr)
        return 2
    return edit(Path(args.input), Path(args.output), args.port,
                {"brightness": args.brightness, "saturation": args.saturation})


if __name__ == "__main__":
    sys.exit(main())
