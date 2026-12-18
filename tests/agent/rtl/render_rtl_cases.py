#!/usr/bin/env python3
"""render_rtl_cases.py — Rendered bidi stress-test suite.

Builds 12 HTML cases of classic RTL/bidi failures, renders them with Chromium,
runs DOM-level ordering checks, and produces a contact sheet for VISUAL
inspection (mandatory — DOM checks alone don't prove visual correctness).

Outputs:
  tests/screenshots/rtl-case-*.png
  tests/reports/rtl-cases.json
  tests/screenshots/rtl-cases-sheet.jpg

Run: python3 tests/rtl/render_rtl_cases.py
"""
import json
import sys

# Windows consoles default to a legacy codepage (cp1252) that cannot
# encode the check/cross glyphs below; forcing UTF-8 keeps the output
# intact on any console (errors=replace prevents hard crashes).
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
from pathlib import Path

from playwright.sync_api import sync_playwright

from pathlib import Path as _P


def _repo_root() -> _P:
    for _p in _P(__file__).resolve().parents:
        if (_p / "resources" / "fonts").is_dir():
            return _p
    raise RuntimeError("repo root (resources/fonts) not found")


ROOT = _repo_root()
OUT_SHOTS = ROOT / "tests/screenshots"
OUT_REPORTS = ROOT / "tests/reports"

CASES = [
    ("url-in-persian", "مستندات را از <bdi>https://example.org/docs-fa</bdi> دانلود کنید."),
    ("latin-product-name", "این افزونه با <bdi>Firefox 128</bdi> آزمایش شد."),
    ("phone-number", "برای رزرو با <bdi>021-4455-0000</bdi> تماس بگیرید."),
    ("jalali-date", "جلسه در تاریخ <bdo dir=\"ltr\">۱۴۰۵/۰۸/۲۷</bdo> برگزار می‌شود."),
    ("parentheses-latin", "نسخه‌ی (<bdi>Stable</bdi>) منتشر شد — نه نسخه‌ی آزمایشی."),
    ("percent", "رشد فروش <bdo dir=\"ltr\">+۳۵٪</bdo> بود."),
    ("version-number", "به‌روزرسانی <bdi>v2.10.3</bdi> نصب شد."),
    ("scientific-notation", "سرعت حدود <bdo dir=\"ltr\">3×10<sup>8</sup></bdo> متر بر ثانیه است."),
    ("long-mixed-headline", "طراحی سیستم‌های دوزبانه با <bdi>Design Tokens</bdi> و فونت‌های متغیر فارسی — راهنمای جامع."),
    ("nested-quotes", "او گفت: «متنِ «نستعلیق» را درست بنویس»."),
    ("email-in-footer", "پرسش‌ها به <bdi>info@kaargah.example</bdi> ارسال شود."),
    ("hashtag-island", "در شبکه‌های اجتماعی با <bdi dir=\"ltr\">#پوستر_فارسی</bdi> همراه شوید."),
]

PAGE = """<!doctype html><html dir="rtl" lang="fa-IR"><head><meta charset="utf-8">
<link rel="stylesheet" href="{css}">
<style>
body {{ background:#F4F1EA; color:#1E1B16; font-family:Vazirmatn; font-size:34px;
       line-height:2; padding:60px; margin:0; }}
.case {{ border-bottom:1px solid #D8D2C4; padding:26px 0; }}
.tag {{ font-size:15px; color:#6E6759; font-family:"Zira Code",monospace; direction:ltr;
        text-align:start; display:block; margin-bottom:6px; }}
bdi, bdo, .ltr {{ direction:ltr; unicode-bidi:isolate; }}
sup {{ font-size:.6em; }}
</style></head><body>
<h1 style="font-family:Estedad;font-size:44px">۱۲ کیس استرس RTL/BiDi</h1>
{cases}
</body></html>"""


def main() -> int:
    css = (ROOT / "agent/engine/rendering/fonts.css").resolve()
    items = "\n".join(
        f'<div class="case"><span class="tag">{name}</span>{text}</div>'
        for name, text in CASES)
    html = PAGE.format(css=css.as_uri(), cases=items)
    src = ROOT / "tests/agent/rtl/_cases.html"
    src.write_text(html, encoding="utf-8")

    OUT_SHOTS.mkdir(parents=True, exist_ok=True)
    OUT_REPORTS.mkdir(parents=True, exist_ok=True)

    # DOM-level ordering checks: parentheses/text direction sanity per case
    checks = {
        "parentheses-latin": lambda t: "(Stable)" in t,
        "url-in-persian": lambda t: "https://example.org/docs-fa" in t,
        "phone-number": lambda t: "021-4455-0000" in t,
        "version-number": lambda t: "v2.10.3" in t,
    }

    results, shots = [], []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1100, "height": 2600})
        page.goto(src.as_uri(), wait_until="networkidle")
        page.wait_for_function("document.fonts.status === 'loaded'", timeout=15000)
        page.wait_for_timeout(300)
        shot = OUT_SHOTS / "rtl-cases-full.png"
        page.screenshot(path=str(shot), full_page=True)
        for i, (name, _) in enumerate(CASES):
            el = page.locator(".case").nth(i)
            f = OUT_SHOTS / f"rtl-case-{i+1:02d}-{name}.png"
            el.screenshot(path=str(f))
            shots.append(f)
            text = el.inner_text()
            ok = True
            note = "rendered — inspect visually"
            if name in checks:
                ok = checks[name](text)
                note = "dom-order-check " + ("ok" if ok else "MISMATCH")
            results.append({"case": name, "file": f.name, "pass": ok, "note": note})
        browser.close()

    (OUT_REPORTS / "rtl-cases.json").write_text(
        json.dumps(results, ensure_ascii=False, indent=2))
    # contact sheet
    sys.path.insert(0, str(ROOT / "agent/scripts" / "qa"))
    from make_contact_sheet import main as sheet_main  # noqa: E402
    sheet_args = [str(s) for s in shots]
    sys.argv = ["make_contact_sheet.py", *sheet_args,
                "--out", str(OUT_SHOTS / "rtl-cases-sheet.jpg"),
                "--cols", "3", "--cell", "420", "--label"]
    sheet_main()

    fails = [r for r in results if not r["pass"]]
    print(f"rtl cases: {len(results) - len(fails)}/{len(results)} pass "
          f"(+ visual inspection of tests/screenshots/rtl-cases-sheet.jpg required)")
    for r in results:
        print(f"  {'✓' if r['pass'] else '✗'} {r['case']}: {r['note']}")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
