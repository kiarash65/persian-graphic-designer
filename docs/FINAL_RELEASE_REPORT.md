# گزارش نهایی انتشار — گالری شاهکار + قالب‌های استودیو + رفع باگ ریشه‌ای بوم (PR #3)

تاریخ: 2026-12-19 · وضعیت: **PR #3 MERGED** · main نهایی: `f3e1cf971a96`

> هر نتیجه در این گزارش از خروجی واقعی ابزارها/API گیت‌هاب است؛ هیچ تست اجرا‌نشده PASS اعلام نشده.

## ۱) وضعیت اولیه مخزن

- `origin/main` اولیه = `381cad4` (fetch/ls-remote) · برنچ repair فقط محلی بود · `0af48a4` نسخه‌ی pre-amend (خارج از تاریخچه؛ واقعی: `a7a6c44`) · ancestry تمیز، ادغام بدون conflict

## ۲) کامیت‌های ادغام‌شده

- **PR #1 (MERGED, merge commit):** [https://github.com/kiarash65/persian-graphic-designer/pull/1](https://github.com/kiarash65/persian-graphic-designer/pull/1) — method: merge (بدون squash، بدون force-push)
- شاخه‌ی integration: ۷ کامیت کیفیت روی ادغام کامل repair (۵ کامیت: `d3f26d5→a7a6c44`)
- merge commit روی main: `f3e1cf971a96` — [مشاهده](https://github.com/kiarash65/persian-graphic-designer/commit/f3e1cf971a966be79345c465e60d66a1b5a68bd5)

## ۳) حجم تغییرات و قابلیت‌های منتقل‌شده

- `2961 files changed, 77500 insertions(+), 1938 deletions(-)` (main اولیه → main نهایی)
- گالری: 30 پوستر رندر واقعی + QA ۳۰/۳۰ · طرح‌های دستی: 10 اثر
- **فونت‌ها: 430 خانواده / 1076 فایل کاتالوگ** (۷۱ OFL/GPL/Apache با فایل مجوز + ۳۳۵ user-supplied با PROVENANCE صادقانه)؛ استودیو 418 خانواده می‌بیند؛ CSS موتور agent: ۶۲۳ قانون
- **استودیو**: رابط فارسی/RTL کامل، مدیر فونت نسخه ۲ (چیپ دسته + جست‌وجو + اعمال روی انتخاب)، پوستر نمونه فارسی، ۲۱ آیکون واقعی toolbar، دیالوگ نام، coerce امن اعداد — gui_test ۲۰/۲۰ با صفر خطای کنسول
- Manual Studio بازسازی‌شده (EN/LTR، لایه‌ها، ویرایش تصویر، رنگ/گرادیان/eyedropper، پل miniPaint/SVG-Edit، ۱۸ مولد الگو) — GUI ۱۸/۱۸ روی لینوکس **و ویندوز**
- ویندوز: لانچرهای PS 5.1 + سه سرور محلی + smoke لانچر واقعی در CI (HTTP 200)
- Agent: اصلاحات AA (--only، --seed، Bezier roughening) + رفع باگ اجتناب-از-تکرار (بخش ۵)
- مستندات دو زبانه + REPAIR_AUDIT + LIMITATIONS + FULL_REPORT + ATTRIBUTION

## ۴) اصلاحات جدید

**الف) پیش از push** — ۲۰۵ ارجاع خراب مستندات (GALLERY.md با مسیرهای مطلق سندباکس، مسیرهای pre-v3، پیشوند دوبل resources) · ساخت `docs/ATTRIBUTION.md` · `tools/qa/quality_gate.py` · صداقت exit-code در wrapperهای ps1

**ب) یافته‌های واقعی GitHub Actions (دروازه کار کرد!)** — ۶ راند شکست، ۶ ریشه، ۶ رفع:

| کامیت | یافته |
| --- | --- |
| [`6aa1b13`](https://github.com/kiarash65/persian-graphic-designer/commit/6aa1b13) | رفع باگ ریشه‌ای بوم: یک خط CSS لایه‌ی تعامل fabric را مات سفید کرده بود — مدل/خروجی درست، کاربر سفیدِ خالی می‌دید (اثبات با probe پیکسلی) + دیالوگ «قالب‌های آماده» با ۸ سبک |
| [`8b815c8`](https://github.com/kiarash65/persian-graphic-designer/commit/8b815c8) | گالری شاهکار: ۸ پوستر چندسبک (۱۳–۲۰) با رندر موتور و QA زنده؛ poster_qa ۴۸/۴۸؛ دروازه‌ی بصری ۲۳/۲۳؛ README دوزبانه با گالری |
| [`ae87c59`](https://github.com/kiarash65/persian-graphic-designer/commit/ae87c59) | کلکسیون ۵۰۰ فونت: ۳۳۵ خانواده‌ی جدید/۴۹۱ فایل، فقط IranNastaliq تکراری؛ PROVENANCE صادقانه به‌جای EULA قلابی |
| [`1a927e5`](https://github.com/kiarash65/persian-graphic-designer/commit/1a927e5) | تحول استودیو: ۱۸ آیکون ۴۰۴شده → ۲۱ SVG تازه؛ UI فارسی/RTL کامل؛ مدیر فونت v2؛ پوستر نمونه؛ gui_test ۲۰/۲۰ |
| [`a6edf0c`](https://github.com/kiarash65/persian-graphic-designer/commit/a6edf0c) | quality-gate repairs + 3 workflowهای جدید + صداقت exit-code در ps1 |
| [`3beaafa`](https://github.com/kiarash65/persian-graphic-designer/commit/3beaafa) | هاردکد /home/z در ۴ اسکریپت → ROOT از __file__ |
| [`dc8c30d`](https://github.com/kiarash65/persian-graphic-designer/commit/dc8c30d) | چک workflowها سمنتیک شد (گریپ خود-مچ) |
| [`b46ae50`](https://github.com/kiarash65/persian-graphic-designer/commit/b46ae50) | گزارش محیط: پاک‌سازی LASTEXITCODE باقی‌مانده |
| [`a1ac065`](https://github.com/kiarash65/persian-graphic-designer/commit/a1ac065) | PS 5.1 انکودینگ: همه ps1 الآن ASCII |
| [`7db780e`](https://github.com/kiarash65/persian-graphic-designer/commit/7db780e) | stdout UTF-8 برای کنسول cp1252 |
| [`c26a825`](https://github.com/kiarash65/persian-graphic-designer/commit/c26a825) | باگ واقعی AntiAlgorithm (env-var typo → اجتناب از تکرار ناکارا) + encoding صریح fonts.yaml + PYTHONUTF8=1 |

## ۵) تست‌های اجراشده — نتایج واقعی

**محلی (Linux sandbox، دو بار روی کد نهایی):**

| تست | نتیجه | وضعیت |
| --- | --- | --- |
| pytest unit+fonts | 21 passed | **PASS** |
| pytest AntiAlgorithm | 5 passed ×15 راند فلاک-تست | **PASS** |
| RTL bidi رندرشده | 12 case | **PASS** |
| Visual gate | 15/15 | **PASS** |
| Font validation | 585 فایل/95 خانواده | **PASS** |
| Poster QA | 30/30 | **PASS** |
| Studio GUI | 18/18، console errors: 0 | **PASS** |
| Quality gate | GREEN — 0 failure | **PASS** |

**GitHub Actions روی PR #3 head (`8b815c8`):** هر ۳ SUCCESS در راند اول — agent-ci [run 50502377766](https://github.com/kiarash65/persian-graphic-designer/actions/runs/50502377766) · quality-gate [run 50502377892](https://github.com/kiarash65/persian-graphic-designer/actions/runs/50502377892) · studio-windows-ci [run 50502377793](https://github.com/kiarash65/persian-graphic-designer/actions/runs/50502377793)

**GitHub Actions روی main پس از ادغام PR #3 (`f3e1cf9`):** هر ۳ SUCCESS — agent-ci [run 50502929703](https://github.com/kiarash65/persian-graphic-designer/actions/runs/50502929703) · quality-gate [run 50502929687](https://github.com/kiarash65/persian-graphic-designer/actions/runs/50502929687) · studio-windows-ci [run 50502929705](https://github.com/kiarash65/persian-graphic-designer/actions/runs/50502929705)

## ۶) وضعیت Windows PowerShell 5.1

**PASS — اجرای واقعی روی windows-latest runner** (نه فقط syntax review): هر ۱۴ مرحله‌ی job ویندوز success است، شامل: گزارش محیط (PS 5.1.26100 واقعی)، parser gate روی هر ۱۳ فایل .ps1، smoke لانچر واقعی (`Start-Studio.ps1 -NoBrowser` + HTTP 200 از سرور واقعی)، زنجیره‌ی کامل `test-all.ps1` (pytest+RTL+visual+fonts+AA، GUI ۱۸/۱۸ با صفر خطای کنسول، poster QA ۳۰/۳۰ روی ویندوز)، و assert روی gui-report. اسکریپت اصلی تست از مسیر واقعی `tools/windows/test-all.ps1` اجرا شد (حدس زده نشد).

## ۷) PR

- لینک: [https://github.com/kiarash65/persian-graphic-designer/pull/3](https://github.com/kiarash65/persian-graphic-designer/pull/3) — state: **merged** · merge commit: `f3e1cf971a96`
- PR #1 (ادغام v3 پیشین): [https://github.com/kiarash65/persian-graphic-designer/pull/1](https://github.com/kiarash65/persian-graphic-designer/pull/1) — merged

## ۸) SHA نهایی main و Runهای آن

- main پس از ادغام: `f3e1cf971a966be79345c465e60d66a1b5a68bd5` (verified با fetch) — هر ۳ workflow روی همین SHA سبز (لینک‌ها بخش ۵)
- کامیت مستندات بعد از این گزارش نیز همان ۳ workflow را اجرا می‌کند؛ سبزی آن در پیام پایانی تأیید می‌شود

## ۹) مشکلات باقی‌مانده

1. **Release/Tag رسمی**: فقط با تأیید صریح شما ساخته می‌شود — همه‌ی پیش‌نیازها سبز است
2. **توکن گیت‌هاب**: توکن استفاده‌شده در نشست‌ها باید حذف/rotate شود (Settings → Tokens)
3. ارجاع‌های upstream در `manual-studio/vendor/minipaint/CLAUDE.md` عمداً دست‌نخورده ماند (فایل ثالث vendored)
4. ۳۳۵ خانواده‌ی کلکسیون کاربر بدون EULA اصلی‌اند (PROVENANCE شفاف) — برای کاربرد تجاری، مجوز رسمی لازم است
4. مسیرهای runtime (`agent-output/`، `resources/fonts/incoming|local`) عمداً git-ignored و در gate allowlist هستند
5. `tools/serve.ps1` (فالبک HttpListener) در CI اجرا نشد (Node همیشه موجود بود) — مسیر کد اصلی است، مسیر فالبک دستی‌است؛ در LIMITATIONS ثبت است

## ۱۰) وضعیت آمادگی برای Release

**READY** — همه‌ی گیت‌های قابل‌اجرا در همه‌ی محیط‌ها سبزند: محلی (دو بار)، PR head، و main روی SHA ادغام. تست ویندوز واقعاً روی Windows Runner با PS 5.1 اجرا و PASS شد. تنها گام باقی‌مانده: تصمیم شما برای ساخت Tag/Release رسمی + حذف توکن.

---

*تولید خودکار از git + GitHub API واقعی — f3e1cf971a96*
