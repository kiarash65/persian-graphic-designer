#!/usr/bin/env python3
"""check_clarify_decision.py — testable mirror of the CLARIFY_PROTOCOL §1/§3
decision logic.

The agent's Step-0 behavior, as pure data so it can be unit-tested without a
model: score the request against the six-point checklist, then decide
ASK (3–5 questions, two fixed) or SKIP (fast mode: fully explicit brief,
or the user opted out)."""
from __future__ import annotations

import json
import re
import sys

SIX_POINTS = {
    "purpose": ["برای چه", "کاربرد", "کجا", "بنر خیابان", "پوستر a3", "استوری", "قفسه", "بض"],
    "audience": ["مخاطب", "برای چه کسی", "مردم", "مشتریان", "دانشجو"],
    "content": ["متن", "شماره", "آدرس", "قیمت", "تاریخ:", "این متن", "متنش"],
    "format": ["a3", "a4", "1080", "میلی‌متر", "mm", "سایز", "اندازه"],
    "freedom": ["عیناً", "آزادی", "خودت بهتر", "سلیقه‌ات"],
    "production": ["چاپ", "دیجیتال", "bleed", "cmyk", "برند", "ددلاین"],
}
OPT_OUT = ["سؤال نپرس", "سوال نپرس", "سریع", "بدون سؤال"]


def evaluate(request: str) -> dict:
    """Return decision + which checklist points are clear/unclear."""
    text = request.lower()
    if any(opt in text for opt in OPT_OUT):
        return {"decision": "SKIP_FAST_MODE", "clear": "all", "unclear": [],
                "questions": 0, "fixed": ["anti-algorithm", "freedom (assumed)"]}
    clear = [k for k, needles in SIX_POINTS.items() if any(n in text for n in needles)]
    unclear = [k for k in SIX_POINTS if k not in clear]
    if not unclear:
        return {"decision": "SKIP_EXPLICIT", "clear": "all", "unclear": [],
                "questions": 0, "fixed": []}
    # 3–5 questions: the two fixed + up to three dynamic (never filler)
    n = min(5, max(3, 2 + len(unclear)))
    return {"decision": "ASK", "clear": clear, "unclear": unclear,
            "questions": n, "fixed": ["anti-algorithm", "freedom"]}


def main() -> int:
    path = sys.argv[1] if len(sys.argv) > 1 else None
    req = (open(path, encoding="utf-8").read() if path
           else sys.stdin.read())
    print(json.dumps(evaluate(req), ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
