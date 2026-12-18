#!/usr/bin/env python3
"""fill_license_texts.py — Ensure every bundled family ships a license file.
Families whose source archive lacked license text get the canonical license
text (SIL OFL 1.1 / Apache-2.0 / GPL-2.0) with a provenance header."""
import json
import sys
import urllib.request
from pathlib import Path

import yaml

from pathlib import Path as _P


def _repo_root() -> _P:
    for _p in _P(__file__).resolve().parents:
        if (_p / "resources" / "fonts").is_dir():
            return _p
    raise RuntimeError("repo root (resources/fonts) not found")


ROOT = _repo_root()
CAT = ROOT / "resources/fonts/catalog/fonts.yaml"
LIC = ROOT / "resources/fonts/licenses"
UA = {"User-Agent": "persian-graphic-designer/0.1"}

SOURCES = {
    "OFL-1.1": "https://raw.githubusercontent.com/spdx/license-list-data/main/text/OFL-1.1.txt",
    "Apache": "https://raw.githubusercontent.com/spdx/license-list-data/main/text/Apache-2.0.txt",
    "GPL": "https://raw.githubusercontent.com/spdx/license-list-data/main/text/GPL-2.0-only.txt",
}


def fetch(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8", errors="replace")


def main() -> int:
    catalog = yaml.safe_load(open(CAT))
    cache = {}
    fixed = 0
    for e in catalog:
        if not (e.get("bundled") and e.get("downloaded")):
            continue
        lid = LIC / e["id"]
        if lid.exists() and any(lid.iterdir()):
            continue
        lic = e.get("license") or ""
        kind = "OFL-1.1" if "OFL" in lic else ("Apache" if "Apache" in lic else "GPL")
        if kind not in cache:
            cache[kind] = fetch(SOURCES[kind])
        lid.mkdir(parents=True, exist_ok=True)
        name = {"OFL-1.1": "OFL-1.1.txt", "Apache": "LICENSE-Apache-2.0.txt",
                "GPL": "LICENSE-GPL-2.0.txt"}[kind]
        header = (f"# License text for family: {e['id']} ({e.get('family_name') or ''})\n"
                  f"# License type: {e.get('license')} — per Awesome-Persian-Fonts dataset metadata\n"
                  f"# Font source: {e.get('source')}\n"
                  f"# Canonical license text follows ({SOURCES[kind]}):\n\n")
        (lid / name).write_text(header + cache[kind], encoding="utf-8")
        e["license_file"] = f"{e['id']}/{name}"
        fixed += 1
        print(f"+ {e['id']}: {kind} canonical text with provenance header")
    CAT.write_text(yaml.safe_dump(catalog, allow_unicode=True, sort_keys=False, width=120))
    print(f"done: {fixed} families got license files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
