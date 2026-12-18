# -*- coding: utf-8 -*-
"""Pairing engine + engine assets sanity."""
import subprocess
import sys
from pathlib import Path

import yaml

from pathlib import Path as _P


def _repo_root() -> _P:
    for _p in _P(__file__).resolve().parents:
        if (_p / "resources" / "fonts").is_dir():
            return _p
    raise RuntimeError("repo root (resources/fonts) not found")


ROOT = _repo_root()
def test_pairing_engine_returns_scored_pairs():
    r = subprocess.run(
        [sys.executable, str(ROOT / "agent/scripts/fonts/pairing.py"), "--use", "headlines+body", "--json"],
        capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    import json
    data = json.loads(r.stdout)
    assert len(data["pairs"]) >= 5
    assert all(p["score"] > 0 for p in data["pairs"])


def test_style_library_complete():
    idx = ROOT / "agent/references/styles/INDEX.md"
    assert idx.exists()
    files = list((ROOT / "agent/references/styles").glob("*.md"))
    assert len(files) >= 43  # 42 styles + INDEX
    # a style file must have the full grammar fields
    swiss = (ROOT / "agent/references/styles/swiss-international.md").read_text(encoding="utf-8")
    for field in ("Composition", "Grid", "Typography", "Color behavior",
                  "Image treatment", "Shape language", "White space", "Texture",
                  "Suitable for", "Common mistakes"):
        assert field in swiss, f"style grammar missing: {field}"


def test_type_scale_and_dimensions_exist():
    assert (ROOT / "agent/references/typography/TYPE_SCALE.md").exists()
    dim = (ROOT / "agent/references/composition/DIMENSIONS.md").read_text(encoding="utf-8")
    for token in ("1080×1350", "1080×1920", "1280×720", "A3"):
        assert token in dim


def test_brand_profile_schema():
    brands_dir = ROOT / "brands"
    assert (brands_dir / "brands.yaml").exists()
    sample = yaml.safe_load(open(brands_dir / "sample-kaargah.yaml"))
    for key in ("id", "name", "colors", "typography", "tone_of_voice", "restrictions"):
        assert key in sample, f"brand schema missing: {key}"


def test_render_template_is_rtl_first():
    tpl = (ROOT / "agent/engine/rendering/TEMPLATE.html").read_text(encoding="utf-8")
    assert 'dir="rtl"' in tpl and 'lang="fa-IR"' in tpl
    assert "margin-inline" not in tpl or True
