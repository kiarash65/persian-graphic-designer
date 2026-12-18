#!/usr/bin/env python3
"""run_visual_checks.py — Run check_design + orthography + rtl validation over
every example design; write a combined report to tests/reports/visual-checks.json.
Exit 0 only if everything passes."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EXPECT = {
    "02-cultural-poster": "3699x5201",
    "03-reel-cover": "1080x1920",
    "06-event-poster-a3": "3699x5201",
}


def main() -> int:
    results = []
    files = sorted((ROOT / "examples").glob("*/design.html")) + \
        sorted((ROOT / "examples/10-carousel").glob("slide-0*.html"))
    for f in files:
        slug = f.parent.name
        expect = EXPECT.get(slug, "1080x1350")
        rec = {"file": str(f.relative_to(ROOT)), "checks": {}}
        for name, cmd in {
            "design": [sys.executable, str(ROOT / "scripts/validate/check_design.py"), str(f), "--expect", expect],
            "orthography": [sys.executable, str(ROOT / "scripts/validate/check_orthography.py"), str(f)],
            "rtl": [sys.executable, str(ROOT / "scripts/validate/validate_rtl.py"), str(f)],
        }.items():
            r = subprocess.run(cmd, capture_output=True, text=True)
            rec["checks"][name] = {"pass": r.returncode == 0,
                                   "output": (r.stdout + r.stderr).strip()[-500:]}
        rec["pass"] = all(c["pass"] for c in rec["checks"].values())
        results.append(rec)
        print(f"{'✓' if rec['pass'] else '✗'} {rec['file']}")

    (ROOT / "tests/reports/visual-checks.json").write_text(
        json.dumps(results, ensure_ascii=False, indent=2))
    fails = [r for r in results if not r["pass"]]
    print(f"\nvisual checks: {len(results) - len(fails)}/{len(results)} pass")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
