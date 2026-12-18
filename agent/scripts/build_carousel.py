#!/usr/bin/env python3
"""build_carousel.py — Generate slides 02–05 of the sample carousel from
authored content (slide-01.html is hand-written and serves as the template)."""
from pathlib import Path

from pathlib import Path as _P


def _repo_root() -> _P:
    for _p in _P(__file__).resolve().parents:
        if (_p / "resources" / "fonts").is_dir():
            return _p
    raise RuntimeError("repo root (resources/fonts) not found")


ROOT = _repo_root()
OUT = ROOT / "examples/agent-generated/10-carousel"

CSS = Path(OUT / "slide-01.html").read_text(encoding="utf-8").split("<style>")[1].split("</style>")[0]

SLIDES = [
    dict(no="۲", title="فونتِ نمایشی برای متن بدنه",
         why="فونت‌های پوستر (لاله‌زار، رقم کوفی) برای تیتر ساخته شده‌اند؛ "
             "پاراگراف با آن‌ها خوانده نمی‌شود و چشم سریع خسته می‌شود.",
         fix="جفت‌فونت کن: تیتر با فونت نمایشی، بدنه با فونت متنی (مثلاً لاله‌زار + وزیرمتن). "
             "ارتفاع خط متن فارسی را ۱٫۸ تا ۲ بگیر.",
         hint="← اسلاید بعد"),
    dict(no="۳", title="نیم‌فاصله‌ی گم‌شده",
         why="«می شود»، «خانه ها» و «کتابِ من» بدون نیم‌فاصله، متن را بی‌کیفیت "
             "و غیرحرفه‌ای نشان می‌دهند — حتی وقتی طراحی خوب است.",
         fix="می‌شود، خانه‌ها، کتابِ من — U+200C را جایگزین فاصله کن و قبل از خروجی، "
             "اسکریپت check_orthography را اجرا کن.",
         hint="← اسلاید بعد"),
    dict(no="۴", title="شلوغی؛ ترس از فضای خالی",
         why="وقتی همه‌چیز بزرگ و پررنگ باشد، هیچ‌چیز دیده نمی‌شود. "
             "پوستر شلوغ در سه ثانیه‌ی اول رد می‌شود.",
         fix="یک عنصر غالب، یک تیتر، یک CTA — بقیه را کوچک و کم‌رنگ کن. "
             "حاشیه‌ی امن حداقل ۶٪ عرض بوم؛ فضای خالی را برنامه‌ریزی کن، اتفاقی رهایش نکن.",
         hint="← اسلاید بعد"),
    dict(no="۵", title="<bdi>RTL</bdi> ساختگی با تراز راست",
         why="متن فارسی که فقط right-align شده، در جمله‌های مخلوط فارسی/انگلیسی "
             "می‌ریزد: پرانتز برعکس، شماره‌ی گوشی جابه‌جا، نشانی‌های وب به‌هم‌ریخته.",
         fix="dir=\"rtl\" روی ریشه، ویژگی‌های منطقی CSS (margin-inline-start)، "
             "و لاتین‌ها داخل <bdi>. هرگز حروف فارسی را دستی معکوس نکن.",
         hint="سیو کن و امتحان کن"),
]

for i, s in enumerate(SLIDES, start=2):
    html = f"""<!doctype html>
<!-- SAMPLE 10 slide {i}/5 — carousel series. نمونه -->
<html dir="rtl" lang="fa-IR">
<head>
<meta charset="utf-8">
<title>کاروسل — اسلاید {i} از ۵</title>
<link rel="stylesheet" href="../../engine/rendering/fonts.css">
<style>{CSS}</style>
</head>
<body>
<main class="canvas">
  <div class="topbar">
    <div class="dot"></div>
    <div class="brand">کارگاه پوستر فارسی</div>
    <div class="pageno">{s['no']} / ۵</div>
  </div>

  <div class="mistake-no">اشتباه {s['no']}</div>
  <div class="slide">
    <h2>{s['title']}</h2>
    <p class="why">{s['why']}</p>
    <div class="fixcard">
      <div class="t">راه فرار</div>
      <p>{s['fix']}</p>
    </div>
  </div>

  <div class="spacer"></div>

  <div class="footline">
    <div class="hint">{s['hint']}</div>
    <div class="cta">{'سیو کن' if i == 5 else 'بعدی'}</div>
  </div>
  <div class="samp">نمونه — کاروسل آموزشی؛ اسلاید {i} از ۵</div>
</main>
</body>
</html>
"""
    (OUT / f"slide-{i:02d}.html").write_text(html, encoding="utf-8")
    print(f"wrote slide-{i:02d}.html")
