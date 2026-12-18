# -*- coding: utf-8 -*-
"""Local tests for the AntiAlgorithm adaptation (no network)."""
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
AA = ROOT / "agent/scripts/antialgorithm"
PY = sys.executable


def run(*args, env_file=None):
    env = None
    if env_file:
        import os
        env = dict(os.environ, ANTIALGORITHM_HISTORY=str(env_file))  # must match
        # the name history.py reads; the old ANTHIALGORITHM_* typo silently
        # disabled tmp-file isolation and polluted the real history file
    return subprocess.run([PY, str(AA / args[0]), *args[1:]],
                          capture_output=True, text=True, cwd=str(AA), env=env)


def test_seed_reproducible_with_flag():
    a = run("seed.py", "visual", "--seed", "42", "--no-log")
    b = run("seed.py", "visual", "--seed", "42", "--no-log")
    assert a.returncode == 0 and b.returncode == 0
    assert a.stdout == b.stdout, "same seed must produce identical rolls"


def test_seed_only_isolates_layout_axis(tmp_path):
    hist = tmp_path / "hist.jsonl"
    base = run("seed.py", "visual", "--seed", "7", env_file=hist)  # logged -> history exists
    assert base.returncode == 0
    before = dict(line.split(": ", 1) for line in base.stdout.strip().splitlines())
    r = run("seed.py", "visual", "--only", "layout", env_file=hist)
    assert r.returncode == 0
    after = dict(line.split(": ", 1) for line in r.stdout.strip().splitlines())
    assert set(after) == set(before), "kept axes must be preserved"
    assert after["layout"] != before["layout"], "the --only axis must be re-rolled"
    for axis in after:
        if axis != "layout":
            assert after[axis] == before[axis], f"{axis} must stay identical"


def test_moves_add_and_show():
    assert run("moves.py", "add", "test: probe move").returncode == 0
    out = run("moves.py", "show", "--last", "1")
    assert "probe move" in out.stdout


def test_rough_beiser_path_changes_d():
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="400" height="400">'
           '<path d="M 50 50 C 150 50 250 150 350 350 L 350 50 Z"/></svg>')
    src = ROOT / "tests/agent/antialgorithm/_tmp_src.svg"
    dst = ROOT / "tests/agent/antialgorithm/_tmp_rough.svg"
    src.write_text(svg)
    r = run("rough.py", str(src), str(dst), "--amount", "1", "--seed", "3")
    assert r.returncode == 0
    out = dst.read_text()
    assert "C " in out and out != svg, "bezier path must be present and altered"
    src.unlink(missing_ok=True); dst.unlink(missing_ok=True)


def test_check_svg_reports_and_renders(tmp_path):
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="600" height="600">'
           '<rect width="600" height="600" fill="#101423"/>'
           '<text x="30" y="90" font-family="Vazirmatn" font-size="40" fill="#F2EDE3">'
           '\u0645\u062a\u0646 \u0622\u0632\u0645\u0648\u0646</text></svg>')
    f = tmp_path / "t.svg"
    f.write_text(svg)
    r = subprocess.run([PY, str(AA / "check_svg.py"), str(f), "--width", "600",
                        "--out", str(tmp_path)], capture_output=True, text=True)
    assert (tmp_path / "t-check-full.png").exists()
    assert "texts checked: 1" in r.stdout
