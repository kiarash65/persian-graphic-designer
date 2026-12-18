#!/usr/bin/env python3
"""moves.py — Creative-move history (read recent moves, record new ones).

Adapted from mankidev/antialgorithm scripts/moves.py (MIT, © 2026 mankidev).

CLI:
  python3 moves.py show [--last N]
  python3 moves.py add "poster: x-ray method, lapis ground"
"""
import argparse
import sys
import time

import history


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("action", nargs="?", default="show", choices=["show", "add"])
    ap.add_argument("text", nargs="*")
    ap.add_argument("--last", type=int, default=12)
    args = ap.parse_args()

    if args.action == "add":
        text = " ".join(args.text).strip()
        if not text:
            print('usage: moves.py add "poster: x-ray method, deep blue ground"')
            return 2
        history.add({"type": "move", "move": text,
                     "date": time.strftime("%Y-%m-%d")})
        print(f"saved: {text}")
        return 0

    recs = history.load("move")[-args.last:]
    if not recs:
        print("no moves saved yet")
    for rec in reversed(recs):
        print(f"{rec.get('date')}  {rec.get('move')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
