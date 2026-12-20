#!/usr/bin/env python3
"""Behavioral tests for the clarify decision logic (CLARIFY_PROTOCOL §1/§3).

Prompts of three kinds — ambiguous, fully-specified, «سؤال نپرس» — must map to
the correct decision: ASK with 3–5 questions (two fixed) / SKIP_EXPLICIT /
SKIP_FAST_MODE."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "agent/scripts/validate"))
from check_clarify_decision import evaluate  # noqa: E402

AMBIGUOUS = [
    "یک بنر بساز",
    "پوستر برای همایش می‌خوام",
    "یه کارت ویزیت قشنگ طراحی کن",
]
EXPLICIT = [
    ("پوستر A3 برای جشنواره‌ی موسیقی؛ مخاطب عموم؛ متن و تاریخ: «جشنواره، ۱ تا ۷ آبان،"
     " تالار وحدت»؛ چاپ با bleed؛ عیناً همین اجرا شود"),
    ("بنر خیابان ۶۰۰×۱۲۰ میلی‌متر برای فروشگاه کتاب؛ مشتریان عابر؛ متنش «افتتاحیه"
     " جمعه ۱۸ مهر»؛ چاپ بنر؛ قیمت و آدرس داخل متن است؛ عیناً همین متن و سبک"),
]
OPT_OUT = [
    "سؤال نپرس، یه پوستر هک‌آتهون بزن",
    "سریع یه استوری برای تخفیف بساز",
]


def test_ambiguous_prompts_ask_3_to_5_with_two_fixed():
    for req in AMBIGUOUS:
        d = evaluate(req)
        assert d["decision"] == "ASK", (req, d)
        assert 3 <= d["questions"] <= 5, (req, d)
        assert d["fixed"] == ["anti-algorithm", "freedom"]


def test_explicit_prompts_skip():
    for req in EXPLICIT:
        d = evaluate(req)
        assert d["decision"] == "SKIP_EXPLICIT", (req, d)
        assert d["questions"] == 0


def test_opt_out_prompts_skip_fast_mode():
    for req in OPT_OUT:
        d = evaluate(req)
        assert d["decision"] == "SKIP_FAST_MODE", (req, d)


def test_partial_brief_asks_and_names_unclear_points():
    # freedom level not stated → the six-point checklist is incomplete → ASK
    d = evaluate("بنر خیابان ۶۰۰×۱۲۰ میلی‌متر برای فروشگاه کتاب؛ مشتریان عابر؛"
                 " متنش «افتتاحیه جمعه ۱۸ مهر»؛ چاپ بنر؛ قیمت و آدرس داخل متن است")
    assert d["decision"] == "ASK"
    assert "freedom" in d["unclear"] and "format" in d["clear"]
    assert d["questions"] == 3
