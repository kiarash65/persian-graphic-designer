# -*- coding: utf-8 -*-
"""Font catalog integrity: files exist, open with fontTools, bundled families
carry licenses, Persian-complete claims hold."""
import sys
from pathlib import Path

import pytest
import yaml
from fontTools.ttLib import TTFont

from pathlib import Path as _P


def _repo_root() -> _P:
    for _p in _P(__file__).resolve().parents:
        if (_p / "resources" / "fonts").is_dir():
            return _p
    raise RuntimeError("repo root (resources/fonts) not found")


ROOT = _repo_root()
CATALOG = yaml.safe_load(open(ROOT / "resources/fonts/catalog/fonts.yaml", encoding="utf-8"))
PERSIAN = [0x067E, 0x0686, 0x0698, 0x06AF, 0x06A9, 0x06CC, 0x0622, 0x0621, 0x060C]

bundled = [e for e in CATALOG if e.get("bundled") and e.get("downloaded")]


def test_catalog_has_broad_inventory():
    assert len(bundled) >= 60, f"bundled families: {len(bundled)}"


def test_every_bundled_file_exists_and_opens():
    for e in bundled:
        for f in e.get("files", []):
            p = ROOT / "resources/fonts/open" / f["file"]
            assert p.exists(), f"missing: {e['id']}/{f['file']}"
            ft = TTFont(str(p), fontNumber=0, lazy=True)
            assert ft["maxp"].numGlyphs > 50, f"too few glyphs: {f['file']}"
            ft.close()


def test_bundled_families_ship_license_files():
    for e in bundled:
        lid = ROOT / "resources/fonts/licenses" / e["id"]
        ok = lid.exists() and any(lid.iterdir())
        if not ok and e.get("license_file"):
            ok = (ROOT / "resources/fonts/licenses" / e["license_file"]).exists()
        assert ok, f"no license file shipped for {e['id']}"


def test_persian_complete_claims_are_true():
    for e in bundled:
        if e.get("persian_coverage_warning"):
            continue
        f = e["files"][0]
        p = ROOT / "resources/fonts/open" / f["file"]
        cmap = TTFont(str(p), fontNumber=0, lazy=True).getBestCmap()
        missing = [hex(c) for c in PERSIAN if c not in cmap]
        assert not missing, f"{e['id']} claims Persian-complete but misses {missing}"


def test_no_commercial_fonts_bundled():
    banned = {"iran-sans", "iran-yekan", "yekan-bakh", "dana"}
    for e in bundled:
        assert e["id"] not in banned, f"commercial font bundled: {e['id']}"


def test_non_bundled_entries_have_status():
    for e in CATALOG:
        if e.get("bundled"):
            continue
        assert e.get("license_status"), f"{e['id']} missing license_status"


def test_fonts_css_covers_bundled_families():
    css = (ROOT / "agent/engine/rendering/fonts.css").read_text(encoding="utf-8")
    assert css.count("@font-face") >= len(bundled)
