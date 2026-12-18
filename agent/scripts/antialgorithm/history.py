#!/usr/bin/env python3
"""history.py — JSONL history for the AntiAlgorithm engine (seeds + creative
moves). Adapted from mankidev/antialgorithm history.py (MIT, © 2026 mankidev):
same JSONL record shape and pruning concept, but stored repo-locally under
agent-output/ so the agent's history travels with the project."""
import json
import os
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # agent/scripts/antialgorithm → repo root
DEFAULT = ROOT / "agent-output" / "antialgorithm-history.jsonl"
LIMIT = 300


def history_path() -> Path:
    return Path(os.environ.get("ANTIALGORITHM_HISTORY", str(DEFAULT)))


def load(kind: str | None = None) -> list[dict]:
    p = history_path()
    if not p.exists():
        return []
    out = []
    for line in p.read_text(encoding="utf-8", errors="replace").splitlines():
        line = line.strip().lstrip("\ufeff")
        if not line:
            continue
        try:
            rec = json.loads(line)
        except Exception:
            continue
        if isinstance(rec, dict) and (kind is None or rec.get("type") == kind):
            out.append(rec)
    return out


def add(rec: dict) -> None:
    p = history_path()
    p.parent.mkdir(parents=True, exist_ok=True)
    rec = dict(rec)
    rec.setdefault("date", time.strftime("%Y-%m-%d"))
    entries = load() + [rec]
    entries = entries[-LIMIT:]
    tmp = p.with_suffix(".tmp")
    tmp.write_text("\n".join(json.dumps(e, ensure_ascii=False) for e in entries) + "\n",
                   encoding="utf-8")
    os.replace(tmp, p)


def recent_values(kind: str, axis: str, n: int = 12) -> list[str]:
    vals = []
    for rec in load("seed")[-n:]:
        seed = rec.get("seed", {})
        if rec.get("kind") == kind and axis in seed:
            vals.append(str(seed[axis]))
    return vals


if __name__ == "__main__":
    for rec in load():
        print(rec.get("date"), rec.get("type"), json.dumps(rec, ensure_ascii=False)[:120])
