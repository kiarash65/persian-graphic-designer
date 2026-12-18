#!/usr/bin/env python3
"""serve.py — Static file server for the whole repository (repo root), so the
Manual Studio and its vendored editors (miniPaint, SVG-Edit) are same-origin
and fully offline. No build step, no AI, no network dependencies.

  python3 tools/serve.py [--port 8077]
  → http://127.0.0.1:8077/manual-studio/
"""
import argparse
import functools
import http.server
import socketserver
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8077)
    args = ap.parse_args()
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass

    handler = functools.partial(Quiet, directory=str(ROOT))

    class Server(socketserver.ThreadingTCPServer):
        allow_reuse_address = True

    with Server(("127.0.0.1", args.port), handler) as httpd:
        print(f"repo served at http://127.0.0.1:{args.port}/")
        print(f"Manual Studio:  http://127.0.0.1:{args.port}/manual-studio/")
        print("offline — no AI, no API keys, no telemetry. Ctrl+C to stop.")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
