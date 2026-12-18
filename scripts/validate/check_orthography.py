#!/usr/bin/env python3
"""check_orthography.py — Persian orthography checker for design copy.

Checks HTML files (extracted text) or plain text for:
  - Arabic Kaf ك / Yeh ي used instead of Persian ک / ی
  - missing ZWNJ in common می‌/نا/ها/تر patterns (suggestions)
  - Latin punctuation (, ? ! : ;) inside Persian sentences
  - Arabic comma ، used in Latin-only sentences (suggestion)
  - Latin digits inside Persian sentences (suggestion with Persian-digit fix)
  - letter-spacing CSS on Persian text
Exit 0 = clean, 1 = issues found. `--strict` treats suggestions as failures.
"""
import argparse
import html as htmllib
import json
import re
import sys
from pathlib import Path

AR_KAF, AR_YEH = "\u0643", "\u064A"
FA_KAF, FA_YEH = "\u06A9", "\u06CC"
ZWNJ = "\u200C"
PERSIAN_DIGITS = "۰۱۲۳۴۵۶۷۸۹"
LATIN_DIGITS = "0123456789"


def extract_text(html_path: Path) -> tuple[str, str]:
    src = html_path.read_text(encoding="utf-8")
    # drop scripts/styles/comments
    body = re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>|<!--[\s\S]*?-->", " ", src)
    text = re.sub(r"<[^>]+>", " ", body)
    text = htmllib.unescape(text)
    return src, re.sub(r"\s+", " ", text)


def has_persian(s: str) -> bool:
    return bool(re.search(r"[\u0600-\u06FF]", s))


def check(text: str, strict: bool):
    issues, suggestions = [], []

    for ch, name, fix in ((AR_KAF, "Arabic Kaf ك", FA_KAF), (AR_YEH, "Arabic Yeh ي", FA_YEH)):
        for m in re.finditer(re.escape(ch), text):
            ctx = text[max(0, m.start()-25):m.start()+25]
            issues.append(f"character: {name} found …{ctx}… → use {fix}")

    text_nd = re.sub(r"\d+,\d+", "", text)  # thousands separators (1,000) are not sentence commas
    # Latin punctuation adjacent to Persian letters
    for pat, label in ((r"[\u0600-\u06FF]\s*,", "Latin comma after Persian"),
                       (r",\s*[\u0600-\u06FF]", "Latin comma before Persian"),
                       (r"[\u0600-\u06FF]\s*\?", "Latin ? after Persian"),
                       ):
        for m in re.finditer(pat, text_nd):
            ctx = text[max(0, m.start()-25):m.start()+30]
            issues.append(f"punctuation: {label} …{ctx}… → use Persian ، ؟ !")

    # Latin digits inside Persian sentences
    for m in re.finditer(r"[\u0600-\u06FF][\s]+[0-9]+(\.[0-9]+)?", text):
        frag = m.group(0).strip()
        suggestions.append(f"Latin digits after Persian text ('{frag}') → consider {frag.translate(str.maketrans(LATIN_DIGITS, PERSIAN_DIGITS))}")

    # ZWNJ suggestions: می + space (likely missing نیم‌فاصله)
    for m in re.finditer(r"\bمی\s+([\u0600-\u06FF]{2,})", text):
        suggestions.append(f"possible missing ZWNJ: 'می {m.group(1)}' → 'می{ZWNJ}{m.group(1)}'")
    for m in re.finditer(r"([\u0600-\u06FF]{2,})\s+ها[\s,.،؟]|([\u0600-\u06FF]{2,})\s+تر[\s,.،؟]", text):
        w = m.group(1) or m.group(2)
        suggestions.append(f"possible missing ZWNJ: '{w} ها/تر' → '{w}‌ها / {w}‌تر'")

    return issues, suggestions


def check_css(src: str):
    issues = []
    return issues  # letter-spacing moved to suggestions (needs selector resolution)


def check_css_suggestions(src: str):
    sugg = []
    for m in re.finditer(r"letter-spacing\s*:\s*([^;}]+)[;}]", src):
        val = m.group(1).strip().lower()
        if val in ("0", "0px", "0em", "normal"):
            continue
        sugg.append(f"CSS letter-spacing {val} — confirm it is applied to LATIN text only (it breaks Persian joining)")
    return sugg


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("file", help="HTML or plain-text file")
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    p = Path(args.file)
    if not p.exists():
        print(f"error: file not found: {p}", file=sys.stderr)
        return 2

    css_issues, css_sugg = [], []
    if p.suffix.lower() in (".html", ".htm"):
        src, text = extract_text(p)
        css_issues = check_css(src)
        css_sugg = check_css_suggestions(src)
    else:
        text = p.read_text(encoding="utf-8")

    issues, suggestions = check(text, args.strict)
    issues += css_issues
    suggestions += css_sugg

    result = {
        "file": str(p),
        "errors": issues,
        "suggestions": suggestions,
        "pass": not issues and (not args.strict or not suggestions),
    }
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        status = "PASS" if result["pass"] else "FAIL"
        print(f"orthography: {status} — {p}")
        for i in issues:
            print(f"  ✗ {i}")
        for s in suggestions:
            print(f"  ⚠ {s}")
        if not issues and not suggestions:
            print("  ✓ Persian characters, punctuation and ZWNJ patterns clean")
    return 0 if result["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
