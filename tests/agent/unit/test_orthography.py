# -*- coding: utf-8 -*-
"""Unit tests for the Persian orthography checker."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "agent" / "scripts" / "validate"))
from check_orthography import check, check_css, check_css_suggestions  # noqa: E402


def test_persian_clean_text_passes():
    issues, sugg = check("می‌شود و خانه‌ها ساخته شدند؛ آینده با ی و ک فارسی.", strict=False)
    assert issues == []


def test_arabic_kaf_yeh_flagged():
    issues, _ = check("مسئله\u0643 مهم\u064A است.", strict=False)
    joined = " ".join(issues)
    assert "Arabic Kaf" in joined and "Arabic Yeh" in joined


def test_latin_comma_in_persian_flagged():
    issues, _ = check("این یک آزمون است, خوب است.", strict=False)
    assert any("Latin comma" in i for i in issues)


def test_thousands_separator_not_flagged():
    issues, _ = check("قیمت ۱۲۰,۵۰۰ ریال بود.", strict=False)
    assert issues == []


def test_zwnj_suggestion_for_mi_space():
    _, sugg = check("این کار می شود.", strict=False)
    assert any("ZWNJ" in s for s in sugg)


def test_latin_question_mark_flagged_persian_question_not():
    issues, _ = check("حالت شما چطور? خوب است؟", strict=False)
    assert any("?" in i for i in issues)


def test_letter_spacing_zero_is_ok():
    assert check_css("p { letter-spacing: 0; }") == []
    assert check_css_suggestions("p { letter-spacing: 0; }") == []


def test_letter_spacing_value_is_suggestion():
    assert check_css(".x { letter-spacing: 2px; }") == []
    s = check_css_suggestions(".x { letter-spacing: 2px; }")
    assert s and "LATIN" in s[0]


def test_persian_exclamation_is_shared_codepoint():
    # «!» (U+0021) is the exclamation mark Persian uses too — must NOT flag
    issues, _ = check("عالی بود!", strict=False)
    assert issues == []
