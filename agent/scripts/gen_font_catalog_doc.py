#!/usr/bin/env python3
"""gen_font_catalog_doc.py — Generate docs/FONT_CATALOG.md from the live
catalog (bundled families, sources, licenses, coverage) so the doc never
drifts from fonts.yaml."""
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
OUT = ROOT / "docs/FONT_CATALOG.md"

catalog = yaml.safe_load(open(CAT))
bundled = [e for e in catalog if e.get("bundled") and e.get("downloaded")]
unbundled = [e for e in catalog if not (e.get("bundled") and e.get("downloaded"))]

CATS = {}
for e in bundled:
    CATS.setdefault(e["category"], []).append(e)

lines = [
    "# Font Catalog",
    "",
    f"Generated from `fonts/catalog/fonts.yaml` — **{len(bundled)} bundled families**, "
    f"{sum(len(e.get('files', [])) for e in bundled)} font files, all open-licensed "
    "(OFL-1.1 / GPL / Apache-2.0) with license files shipped under `fonts/licenses/`.",
    "",
    "Every family passed the Persian coverage check (پ چ ژ گ ک ی آ ء ،).",
    "Fonts missing U+200C in cmap (e.g. Lalezar, Blaka) still shape ZWNJ correctly",
    "in browsers; that is tracked as a separate `zwnj_in_cmap` flag.",
    "",
]

for cat, fams in sorted(CATS.items()):
    lines.append(f"## {cat} ({len(fams)})")
    lines.append("")
    lines.append("| id | نام فارسی | weights | variable | license | source | usage |")
    lines.append("| --- | --- | --- | --- | --- | --- | --- |")
    for e in sorted(fams, key=lambda x: x["id"]):
        w = e.get("weights") or []
        wr = f"{min(w)}–{max(w)}" if w else "—"
        var = "✓" if e.get("variable") else "—"
        src = (e.get("source") or "").replace("https://", "").rstrip("/")
        usage = ", ".join((e.get("usage") or [])[:3])
        lines.append(
            f"| {e['id']} | {e.get('family_display') or ''} | {wr} | {var} | "
            f"{(e.get('license') or '')[:18]} | {src[:58]} | {usage} |")
    lines.append("")

lines.append(f"## Recorded but NOT bundled ({len(unbundled)})")
lines.append("")
lines.append("Redistribution rights are not established (or the font is commercial).")
lines.append("These stay out of the repo; users may install them locally at their own responsibility.")
lines.append("")
lines.append("| id | نام | license_status | source | note |")
lines.append("| --- | --- | --- | --- | --- |")
for e in sorted(unbundled, key=lambda x: x["id"]):
    lines.append(f"| {e['id']} | {e.get('family_display') or ''} | "
                 f"{e.get('license_status','')} | {(e.get('source') or '').replace('https://','')[:52]} | "
                 f"{(e.get('note') or '')[:70]} |")
lines.append("")
lines.append("Commercial faces (IRANSans, IranYekan, Yekan Bakh, Dana) are marked "
             "NOT_PERMITTED and must never enter the repository — users add them "
             "locally via `fonts/incoming/` with their own license.")

OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"wrote {OUT}: {len(bundled)} bundled, {len(unbundled)} unbundled")
