#!/usr/bin/env python3
"""check_consultant_review.py — mechanical gate for the consultant block.

Validates every examples/agent-generated/*/consultant-review.md (or one given
file) against the rules in references/engagement/CONSULTANT_REVIEW.md:

  1. the three CLARIFY-§4 sections exist (کم دارد / اضافه دارد /
     تصمیم‌های حدسی) plus a non-empty «بعدی چه؟» section
  2. every item line carries a priority label 🔴 🟡 🟢
  3. every item references a concrete element via «...» quotes
  4. an empty «کم دارد» must say so explicitly («🔴: هیچ»)
  5. 3–6 main items across the three sections

Exit 0 = all files pass. This turns the honest review from decoration into a
checked contract — the same philosophy as check_design."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

LABELS = ("🔴", "🟡", "🟢")
SECTION_RE = re.compile(r"^##\s+", re.M)
REQUIRED = ("کم دارد", "اضافه دارد", "تصمیم‌های حدسی", "بعدی چه")
QUOTE_RE = re.compile(r"«[^»]{2,60}»")


def parse_sections(text: str) -> dict[str, list[str]]:
    """Split on ## headings -> {heading: [non-empty lines]}."""
    sections: dict[str, list[str]] = {}
    current = None
    for line in text.splitlines():
        if SECTION_RE.match(line):
            current = line.lstrip("# ").strip()
            sections.setdefault(current, [])
        elif current is not None and line.strip():
            sections[current].append(line.strip())
    return sections


def check_file(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    problems: list[str] = []
    sections = parse_sections(text)

    for req in REQUIRED:
        if not any(req in head for head in sections):
            problems.append(f"section missing: «{req}»")
    if problems:
        return problems

    def find(pref: str) -> list[str]:
        return next(v for k, v in sections.items() if pref in k)

    low, extra, guesses, nxt = (find("کم دارد"), find("اضافه دارد"),
                                find("تصمیم‌های حدسی"), find("بعدی چه"))

    items = [ln for ln in (low + extra) if ln.startswith(("-", "*"))]
    # 5 — 3..6 main items
    if not 3 <= len(items) <= 6:
        problems.append(f"main items = {len(items)}, need 3–6")
    # 4 — empty «کم دارد» must be explicit
    if not items and "🔴: هیچ" not in "\n".join(low):
        problems.append("«کم دارد» خالی است؛ «🔴: هیچ» را صریح بنویس")
    # 2+3 — label + element reference on every item
    for ln in items:
        if not any(lb in ln for lb in LABELS):
            problems.append(f"بدون برچسبِ 🔴/🟡/🟢: {ln[:60]}")
        if not QUOTE_RE.search(ln):
            problems.append(f"بدون ارجاعِ عنصری («...»): {ln[:60]}")
    # decisions: at least one non-empty line
    if not guesses:
        problems.append("«تصمیم‌های حدسی» خالی است")
    # 1 — «بعدی چه؟» non-empty with an actionable bullet
    nxt_items = [ln for ln in nxt if ln.startswith(("-", "*"))]
    if not nxt_items:
        problems.append("«بعدی چه؟» باید دست‌کم یک اقدامِ مشخص داشته باشد")
    return problems


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("file", nargs="?", help="one consultant-review.md")
    ap.add_argument("--all", action="store_true",
                    help="check every examples/agent-generated/* sample")
    args = ap.parse_args()

    if args.all or not args.file:
        root = Path(__file__).resolve().parents[3] / "examples/agent-generated"
        files = sorted(root.glob("*/consultant-review.md"))
        if not files:
            print("no consultant-review.md files found")
            return 1
        bad = 0
        for f in files:
            problems = check_file(f)
            status = "PASS" if not problems else f"FAIL ({len(problems)})"
            print(f"  {status:>4}  {f.parent.name}")
            for p in problems:
                print(f"        ✗ {p}")
            bad += bool(problems)
        print(f"consultant reviews: {len(files) - bad}/{len(files)} pass")
        return 1 if bad else 0

    path = Path(args.file)
    problems = check_file(path)
    if problems:
        print(f"consultant review FAIL — {path}")
        for p in problems:
            print(f"  ✗ {p}")
        return 1
    print(f"consultant review: PASS — {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
