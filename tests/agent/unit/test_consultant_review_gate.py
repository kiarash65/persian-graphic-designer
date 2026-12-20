#!/usr/bin/env python3
"""Negative tests for check_consultant_review.py — the consultant gate must
fail on generic/label-less/empty reviews and pass a compliant one."""
import subprocess
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[3]
CHECK = ROOT / "agent/scripts/validate/check_consultant_review.py"

GOOD = """# ارزیابی مشاور — نمونه

## کم دارد
- 🔴 «چیپِ وزن خالص» — دو خطی شده و روی جدول افتاده
- 🟡 «ناحیه‌ی بارکد» — کدِ رهگیری واقعی هنوز از چاپخانه نیامده
- 🟢 «الگوی کندو» — تزئینی و بی‌خطر

## اضافه دارد
- 🟢 «سطرِ دومِ قصه‌ی برند» — پیام اصلی را می‌پوشاند

## تصمیم‌های حدسی
- پالتِ موم/عسلی حدسی بود — اگر نمی‌خواهی با پالتِ خودت برش می‌گردانم.

## بعدی چه؟
- [🔴] فیلدهای قانونی را از کاربر بگیر و چیک را دوباره اجرا کن.
"""

BAD_GENERIC = GOOD.replace("- 🔴 «چیپِ وزن خالص» — دو خطی شده و روی جدول افتاده",
                           "- می‌شد بهتر باشد")
BAD_NOLABEL = GOOD.replace("- 🔴 «چیپِ وزن خالص» — دو خطی شده و روی جدول افتاده",
                           "- «چیپِ وزن خالص» — دو خطی شده")
BAD_NONEXT = GOOD.replace("- [🔴] فیلدهای قانونی را از کاربر بگیر و چیک را دوباره اجرا کن.", "")
BAD_FEWMANY = "# t\n\n## کم دارد\n- 🔴 «الف» — د\n\n## اضافه دارد\n\n## تصمیم‌های حدسی\n- x\n\n## بعدی چه؟\n- [🟡] y\n"


def run(tmp: Path) -> tuple[int, str]:
    r = subprocess.run([sys.executable, str(CHECK), str(tmp)],
                       capture_output=True, text=True, timeout=60)
    return r.returncode, r.stdout


def test_compliant_review_passes(tmp_path):
    f = tmp_path / "good.md"
    f.write_text(GOOD, encoding="utf-8")
    code, out = run(f)
    assert code == 0, out


def test_generic_unanchored_item_fails(tmp_path):
    f = tmp_path / "generic.md"
    f.write_text(BAD_GENERIC, encoding="utf-8")
    code, out = run(f)
    assert code == 1 and "بدون ارجاعِ عنصری" in out


def test_missing_priority_label_fails(tmp_path):
    f = tmp_path / "nolabel.md"
    f.write_text(BAD_NOLABEL, encoding="utf-8")
    code, out = run(f)
    assert code == 1 and "بدون برچسب" in out


def test_empty_next_what_fails(tmp_path):
    f = tmp_path / "nonext.md"
    f.write_text(BAD_NONEXT, encoding="utf-8")
    code, out = run(f)
    assert code == 1 and "بعدی چه" in out


def test_too_few_items_fails(tmp_path):
    f = tmp_path / "few.md"
    f.write_text(BAD_FEWMANY, encoding="utf-8")
    code, out = run(f)
    assert code == 1 and "3–6" in out
