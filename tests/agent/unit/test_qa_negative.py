#!/usr/bin/env python3
"""Negative tests for the extended check_design checks (v2).

Each fixture under tests/agent/fixtures/qa-negative/ deliberately triggers
exactly one extended check; the clean fixture must pass everything. These are
the proof that a «pass» from check_design actually means something: every
check must FAIL on its broken fixture (mission phase 3, negative tests)."""
import json
import subprocess
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[3]
FIX = ROOT / "tests/agent/fixtures/qa-negative"
CHECK = ROOT / "agent/scripts/validate/check_design.py"


def run(name: str) -> dict:
    for attempt in (1, 2):  # chromium under parallel CI load can flake once
        out = subprocess.run(
            [sys.executable, str(CHECK), str(FIX / name), "--json"],
            capture_output=True, text=True, timeout=180)
        if out.stdout.strip():
            try:
                return json.loads(out.stdout)
            except json.JSONDecodeError:
                pass
    raise AssertionError(f"check_design produced no JSON for {name}\n"
                         f"stdout={out.stdout[-500:]}\nstderr={out.stderr[-800:]}")


def test_text_partially_over_shape_fails():
    res = run("text-over-shape.html")
    assert not res["pass"]
    assert any("partially over solid shape" in d for d in res["defects"])


def test_text_escapes_container_fails():
    res = run("text-escapes-container.html")
    assert not res["pass"]
    assert any("escapes its container" in d for d in res["defects"])


def test_sibling_shapes_overlap_fails():
    res = run("shapes-overlap.html")
    assert not res["pass"]
    assert any("solid shapes overlap" in d for d in res["defects"])


def test_single_line_wrap_fails():
    res = run("single-line-wrapped.html")
    assert not res["pass"]
    assert any("data-single-line" in d and "wrapped" in d for d in res["defects"])


def test_orphan_word_is_warning_not_failure():
    res = run("orphan-word.html")
    assert res["pass"], res["defects"]
    assert any("orphan" in w for w in res.get("warnings", []))


def test_label_missing_and_covered_fields_fail():
    res = run("label-missing-covered.html")
    assert not res["pass"]
    assert any("barcode" in d and "missing" in d for d in res["defects"])
    assert any("origin" in d and "covered" in d for d in res["defects"])


def test_clean_fixture_passes_all_extended_checks():
    res = run("clean.html")
    assert res["pass"], res["defects"]
    assert not res["details"]["shapeText"]
    assert not res["details"]["escape"]
    assert not res["details"]["shapeShape"]
    assert not res["details"]["singleLine"]
    assert not res["details"]["label"]
