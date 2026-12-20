#!/usr/bin/env python3
"""run_visual_checks.py — Run check_design + orthography + rtl validation over
every example design; write a combined report to tests/reports/visual-checks.json.
Exit 0 only if everything passes."""
import json
import subprocess
import sys

# Windows consoles default to a legacy codepage (cp1252) that cannot
# encode the check/cross glyphs below; forcing UTF-8 keeps the output
# intact on any console (errors=replace prevents hard crashes).
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
from pathlib import Path

from pathlib import Path as _P


def _repo_root() -> _P:
    for _p in _P(__file__).resolve().parents:
        if (_p / "resources" / "fonts").is_dir():
            return _p
    raise RuntimeError("repo root (resources/fonts) not found")


ROOT = _repo_root()
EXPECT = {
    "02-cultural-poster": "3699x5201",
    "03-reel-cover": "1080x1920",
    "31-business-card-studio": "1085x649",
    "32-business-card-cafe": "1085x649",
    "33-rollup-festival": "1024x2400",
    "34-street-banner": "3000x600",
    "35-honey-label": "945x1417",
    "36-sticker-sheet": "1772x1181",
    "37-badge-speaker": "1063x1417",
    "38-badge-volunteer": "1063x1417",
    "06-event-poster-a3": "3699x5201",
}


def main() -> int:
    results = []
    files = sorted((ROOT / "examples/agent-generated").glob("*/design.html")) + \
        sorted((ROOT / "examples/agent-generated/10-carousel").glob("slide-0*.html"))
    for f in files:
        slug = f.parent.name
        expect = EXPECT.get(slug, "1080x1350")
        rec = {"file": str(f.relative_to(ROOT)), "checks": {}}
        for name, cmd in {
            "design": [sys.executable, str(ROOT / "agent/scripts/validate/check_design.py"), str(f), "--expect", expect],
            "orthography": [sys.executable, str(ROOT / "agent/scripts/validate/check_orthography.py"), str(f)],
            "rtl": [sys.executable, str(ROOT / "agent/scripts/validate/validate_rtl.py"), str(f)],
        }.items():
            r = subprocess.run(cmd, capture_output=True, text=True)
            rec["checks"][name] = {"pass": r.returncode == 0,
                                   "output": (r.stdout + r.stderr).strip()[-500:]}
        rec["pass"] = all(c["pass"] for c in rec["checks"].values())
        results.append(rec)
        print(f"{'✓' if rec['pass'] else '✗'} {rec['file']}")

    (ROOT / "tests/agent/reports/visual-checks.json").write_text(
        json.dumps(results, ensure_ascii=False, indent=2))
    fails = [r for r in results if not r["pass"]]
    print(f"\nvisual checks: {len(results) - len(fails)}/{len(results)} pass")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
