# گزارش نهایی انتشار — ادغام v3 در main (تکمیل‌شده)

تاریخ: 2026-12-18 · وضعیت: **PR #1 MERGED** · main نهایی: `92f8623c9e01`

> هر نتیجه در این گزارش از خروجی واقعی ابزارها/API گیت‌هاب است؛ هیچ تست اجرا‌نشده PASS اعلام نشده.

## ۱) وضعیت اولیه مخزن

- `origin/main` اولیه = `381cad4` (fetch/ls-remote) · برنچ repair فقط محلی بود · `0af48a4` نسخه‌ی pre-amend (خارج از تاریخچه؛ واقعی: `a7a6c44`) · ancestry تمیز، ادغام بدون conflict

## ۲) کامیت‌های ادغام‌شده

- **PR #1 (MERGED, merge commit):** [https://github.com/kiarash65/persian-graphic-designer/pull/1](https://github.com/kiarash65/persian-graphic-designer/pull/1) — method: merge (بدون squash، بدون force-push)
- شاخه‌ی integration: ۷ کامیت کیفیت روی ادغام کامل repair (۵ کامیت: `d3f26d5→a7a6c44`)
- merge commit روی main: `92f8623c9e01` — [مشاهده](https://github.com/kiarash65/persian-graphic-designer/commit/92f8623c9e01dfaa171612e58c1655884f3e25d1)

## ۳) حجم تغییرات و قابلیت‌های منتقل‌شده

- `2079 files changed, 26800 insertions(+), 1702 deletions(-)` (main اولیه → main نهایی)
- گالری: 30 پوستر رندر واقعی + QA ۳۰/۳۰ · طرح‌های دستی: 10 اثر
- Manual Studio بازسازی‌شده (EN/LTR، لایه‌ها، ویرایش تصویر، رنگ/گرادیان/eyedropper، پل miniPaint/SVG-Edit، ۱۸ مولد الگو) — GUI ۱۸/۱۸ روی لینوکس **و ویندوز**
- ویندوز: لانچرهای PS 5.1 + سه سرور محلی + smoke لانچر واقعی در CI (HTTP 200)
- Agent: اصلاحات AA (--only، --seed، Bezier roughening) + رفع باگ اجتناب-از-تکرار (بخش ۵)
- مستندات دو زبانه + REPAIR_AUDIT + LIMITATIONS + FULL_REPORT + ATTRIBUTION

## ۴) اصلاحات جدید

**الف) پیش از push** — ۲۰۵ ارجاع خراب مستندات (GALLERY.md با مسیرهای مطلق سندباکس، مسیرهای pre-v3، پیشوند دوبل resources) · ساخت `docs/ATTRIBUTION.md` · `tools/qa/quality_gate.py` · صداقت exit-code در wrapperهای ps1

**ب) یافته‌های واقعی GitHub Actions (دروازه کار کرد!)** — ۶ راند شکست، ۶ ریشه، ۶ رفع:

| کامیت | یافته |
| --- | --- |
| [`a6edf0c`](https://github.com/kiarash65/persian-graphic-designer/commit/a6edf0c) | quality-gate repairs + 3 workflowهای جدید + صداقت exit-code در ps1 |
| [`3beaafa`](https://github.com/kiarash65/persian-graphic-designer/commit/3beaafa) | هاردکد /home/z در ۴ اسکریپت → ROOT از __file__ (poster QA در کلون تمیز می‌شکست) |
| [`dc8c30d`](https://github.com/kiarash65/persian-graphic-designer/commit/dc8c30d) | چک workflowها سمنتیک شد (گریپ خود-مچ خودش را سبز نگه نمی‌داشت) |
| [`b46ae50`](https://github.com/kiarash65/persian-graphic-designer/commit/b46ae50) | گزارش محیط: پاک‌سازی LASTEXITCODE باقی‌مانده از probeها |
| [`a1ac065`](https://github.com/kiarash65/persian-graphic-designer/commit/a1ac065) | PS 5.1 نمی‌توانست Start-Studio.ps1 را parse کند (انکودینگ ANSI/smart-quote) — همه ps1 الآن ASCII |
| [`7db780e`](https://github.com/kiarash65/persian-graphic-designer/commit/7db780e) | کرش چاپ ✓/✗ روی کنسول cp1252 → stdout/stderr UTF-8 در ۴ اسکریپت تست |
| [`c26a825`](https://github.com/kiarash65/persian-graphic-designer/commit/c26a825) | غلط env-var در تست AA ایزولاسیون تاریخچه را فلج کرده بود (باگ واقعی tool: اجتناب از تکرار ناکارا) + encoding صریح fonts.yaml + PYTHONUTF8=1 |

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

**GitHub Actions روی PR head (`c26a825`):** هر ۳ SUCCESS — agent-ci [run 50348142357](https://github.com/kiarash65/persian-graphic-designer/actions/runs/50348142357) · quality-gate [run 50348142214](https://github.com/kiarash65/persian-graphic-designer/actions/runs/50348142214) · studio-windows-ci [run 50348142320](https://github.com/kiarash65/persian-graphic-designer/actions/runs/50348142320)

**GitHub Actions روی main (`92f8623c9e01`):** هر ۳ SUCCESS — agent-ci [run 50349110920](https://github.com/kiarash65/persian-graphic-designer/actions/runs/50349110920) · quality-gate [run 50349110705](https://github.com/kiarash65/persian-graphic-designer/actions/runs/50349110705) · studio-windows-ci [run 50349110696](https://github.com/kiarash65/persian-graphic-designer/actions/runs/50349110696)

## ۶) وضعیت Windows PowerShell 5.1

**PASS — اجرای واقعی روی windows-latest runner** (نه فقط syntax review): هر ۱۴ مرحله‌ی job ویندوز success است، شامل: گزارش محیط (PS 5.1.26100 واقعی)، parser gate روی هر ۱۳ فایل .ps1، smoke لانچر واقعی (`Start-Studio.ps1 -NoBrowser` + HTTP 200 از سرور واقعی)، زنجیره‌ی کامل `test-all.ps1` (pytest+RTL+visual+fonts+AA، GUI ۱۸/۱۸ با صفر خطای کنسول، poster QA ۳۰/۳۰ روی ویندوز)، و assert روی gui-report. اسکریپت اصلی تست از مسیر واقعی `tools/windows/test-all.ps1` اجرا شد (حدس زده نشد).

## ۷) PR

- لینک: [https://github.com/kiarash65/persian-graphic-designer/pull/1](https://github.com/kiarash65/persian-graphic-designer/pull/1) — state: **merged** · merge commit: `92f8623c9e01`

## ۸) SHA نهایی main و Runهای آن

- main پس از ادغام: `92f8623c9e01dfaa171612e58c1655884f3e25d1` (verified با fetch) — هر ۳ workflow روی همین SHA سبز (لینک‌ها بخش ۵)
- کامیت مستندات بعد از این گزارش نیز همان ۳ workflow را اجرا می‌کند؛ سبزی آن در پیام پایانی تأیید می‌شود

## ۹) مشکلات باقی‌مانده

1. **Release/Tag رسمی**: طبق مأموریت فقط با تأیید صریح شما ساخته می‌شود — همه‌ی پیش‌نیازها سبز است
2. **توکن گیت‌هاب**: توکن استفاده‌شده در همین نشست باید حذف/rotate شود (Settings → Tokens)
3. ارجاع‌های upstream در `manual-studio/vendor/minipaint/CLAUDE.md` عمداً دست‌نخورده ماند (فایل ثالث vendored)
4. مسیرهای runtime (`agent-output/`، `resources/fonts/incoming|local`) عمداً git-ignored و در gate allowlist هستند
5. `tools/serve.ps1` (فالبک HttpListener) در CI اجرا نشد (Node همیشه موجود بود) — مسیر کد اصلی است، مسیر فالبک دستی‌است؛ در LIMITATIONS ثبت است

## ۱۰) وضعیت آمادگی برای Release

**READY** — همه‌ی گیت‌های قابل‌اجرا در همه‌ی محیط‌ها سبزند: محلی (دو بار)، PR head، و main روی SHA ادغام. تست ویندوز واقعاً روی Windows Runner با PS 5.1 اجرا و PASS شد. تنها گام باقی‌مانده: تصمیم شما برای ساخت Tag/Release رسمی + حذف توکن.

---

*تولید خودکار از git + GitHub API واقعی — 92f8623c9e01*
