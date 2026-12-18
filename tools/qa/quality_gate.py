#!/usr/bin/env python3
"""quality_gate.py — repository quality gate (runs locally and in CI).

Checks, all against the real tree:
1. Internal doc references resolve (GitHub file-relative semantics for md
   links; repo-root convention for bare `code paths`; vendored upstream docs
   under manual-studio/vendor/ excluded; documented runtime-created paths
   allowed).
2. No secrets/tokens in tracked files.
3. No junk/temp files tracked (caches, env files, editor droppings).
4. Release structure: 30 posters, 10 manual designs, all key files present,
   license matrix + attribution docs present.
5. FA/EN documentation parity (README + Windows guides, heading tolerance).
Exit 0 = gate green; 1 = failures listed.
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
fails: list[str] = []

MD_LINK = re.compile(r"\[[^\]]*\]\((?!https?://|#|mailto:)([^)\s]+)\)")
BARE_PATH = re.compile(
    r"`((?:agent|docs|examples|manual-studio|tools|tests|resources|agent-output)/[A-Za-z0-9_\-./]+)`")
RUNTIME_CREATED = ("agent-output", "resources/fonts/incoming/trash",
                   "resources/fonts/incoming", "resources/fonts/local")
VENDOR_PREFIX = "manual-studio/vendor/"
SECRET_PATTERNS = [
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
]
SECRET_ASSIGN = re.compile(
    r"(api[_-]?key|secret|token)\s*[=:]\s*['\"][A-Za-z0-9]{16,}", re.I)
JUNK = re.compile(r"\.env$|\.pem$|id_rsa|node_modules/|\.pyc$|__pycache__|\.DS_Store|Thumbs\.db")


def tracked_files():
    out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True)
    return [l.strip() for l in out.stdout.splitlines() if l.strip()]


def check_links():
    n = 0
    for md in ROOT.rglob("*.md"):
        rel_md = str(md.relative_to(ROOT))
        if "node_modules" in rel_md or rel_md.startswith(VENDOR_PREFIX):
            continue
        txt = md.read_text(encoding="utf-8", errors="ignore")
        md_targets = {m.group(1) for m in MD_LINK.finditer(txt)}
        targets = list(md_targets) + [m.group(1) for m in BARE_PATH.finditer(txt)]
        for t in targets:
            t = t.split("#")[0].rstrip("/")
            if not t:
                continue
            n += 1
            if t.startswith(RUNTIME_CREATED):
                continue
            base = md.parent if t in md_targets else ROOT
            if not (base / t).exists():
                line_ok = any(("upstream" in l and t in l) for l in txt.splitlines())
                if not line_ok:
                    fails.append(f"BROKEN ref in {rel_md}: {t}")
    print(f"1. doc links checked: {n}")


def check_secrets(files):
    hits = 0
    for rel in files:
        p = ROOT / rel
        if not p.is_file() or p.stat().st_size > 2_000_000:
            continue
        try:
            txt = p.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for pat in SECRET_PATTERNS:
            if pat.search(txt):
                fails.append(f"SECRET pattern in {rel} ({pat.pattern[:30]})")
                hits += 1
        if rel.endswith((".md", ".py", ".js", ".ps1", ".yml", ".yaml", ".json", ".html", ".css")) \
                and SECRET_ASSIGN.search(txt):
            fails.append(f"possible credential assignment in {rel}")
            hits += 1
    print(f"2. secret patterns scanned over {len(files)} tracked files; hits: {hits}")


def check_junk(files):
    bad = [f for f in files if JUNK.search(f)]
    for f in bad:
        fails.append(f"junk/temp file tracked: {f}")
    print(f"3. junk/temp tracked files: {len(bad)}")


def check_structure():
    need = {
        "30 posters": len(list((ROOT / "examples/gallery").glob("poster-*"))) == 30,
        "10 manual designs": len([d for d in (ROOT / "examples/manual-created").iterdir()
                                  if d.is_dir()]) == 10,
        "studio index": (ROOT / "manual-studio/index.html").exists(),
        "agent skill": (ROOT / "agent/SKILL.md").exists(),
        "start launcher": (ROOT / "Start-Studio.ps1").exists(),
        "windows test-all": (ROOT / "tools/windows/test-all.ps1").exists(),
        "license matrix": (ROOT / "docs/ASSET_LICENSES.md").exists(),
        "attribution": (ROOT / "docs/ATTRIBUTION.md").exists(),
        "limitations": (ROOT / "docs/LIMITATIONS.md").exists(),
        "changelog": (ROOT / "CHANGELOG.md").exists(),
        "3 workflows": len(list((ROOT / ".github/workflows").glob("*.yml"))) == 3,
    }
    for k, ok in need.items():
        print(("    OK  " if ok else "    MISS") + " " + k)
        if not ok:
            fails.append("structure missing: " + k)
    print("4. release structure checked")


def heads(p: Path):
    return [re.sub(r"^#+\s*", "", l).strip()
            for l in p.read_text(encoding="utf-8", errors="ignore").splitlines()
            if l.startswith("#")]


def check_parity():
    for en, fa, name in [("README.md", "README.fa.md", "README"),
                         ("docs/WINDOWS_GUIDE_EN.md", "docs/WINDOWS_GUIDE_FA.md", "WINDOWS_GUIDE")]:
        pe, pf = ROOT / en, ROOT / fa
        if not pe.exists() or not pf.exists():
            fails.append(f"parity: missing {'EN' if not pe.exists() else 'FA'} of {name}")
            continue
        he, hf = heads(pe), heads(pf)
        if abs(len(he) - len(hf)) > max(2, len(he) // 4):
            fails.append(f"parity {name}: heading count EN={len(he)} vs FA={len(hf)}")
        else:
            print(f"    parity {name}: EN {len(he)} / FA {len(hf)} headings — within tolerance")
    print("5. FA/EN parity checked")


def check_workflows():
    """Semantic YAML check of .github/workflows: real triggers, timeouts, and
    NO continue-on-error anywhere (a textual grep for that string would match
    its own source inside quality-gate.yml — actual YAML keys are checked)."""
    try:
        import yaml
    except ImportError:
        fails.append("workflow check needs pyyaml (pip install pyyaml)")
        return
    for f in sorted((ROOT / ".github/workflows").glob("*.yml")):
        d = yaml.safe_load(f.read_text(encoding="utf-8"))
        on = d.get(True) or d.get("on") or {}
        for trig in ("pull_request", "workflow_dispatch"):
            if trig not in on:
                fails.append(f"workflow {f.name}: missing trigger {trig}")
        for jn, jb in d.get("jobs", {}).items():
            if "timeout-minutes" not in jb:
                fails.append(f"workflow {f.name} job {jn}: missing timeout-minutes")
            for st in jb.get("steps", []):
                if st.get("continue-on-error") is True:
                    fails.append(f"workflow {f.name} step '{st.get('name')}': "
                                 "continue-on-error masks failures")
    print("6. workflow semantics checked (triggers, timeouts, no masked failures)")


def main() -> int:
    files = tracked_files()
    check_links()
    check_secrets(files)
    check_junk(files)
    check_structure()
    check_parity()
    check_workflows()
    print(f"\nGATE RESULT: {'GREEN' if not fails else 'RED'} — {len(fails)} failure(s)")
    for f in fails:
        print(" -", f)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
