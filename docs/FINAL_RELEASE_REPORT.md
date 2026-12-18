# گزارش نهایی انتشار — ادغام v3 در main

تاریخ: 2026-12-18 · شاخه‌ی کاری: `integration/v3-to-main` · HEAD هنگام تولید گزارش: `ade1d85941ea`

> **قانون این گزارش:** هر نتیجه فقط از خروجی واقعی ابزارها؛ تست اجرا‌نشده PASS اعلام نشده است.

## ۱) وضعیت اولیه مخزن

- `origin/main` = `381cad463799` (verified via fetch+ls-remote)
- برنچ `repair/windows-studio-quality`: **فقط محلی** — در remote وجود نداشت (ls-remote فقط main را برگرداند)
- از ۵ کامیت گزارش‌شده، `0af48a4` در تاریخچه برنچ **نیست** (نسخه‌ی pre-amend آن است)؛ کامیت واقعی `a7a6c44` در تاریخچه است
- working tree تمیز؛ هیچ تغییر ذخیره‌نشده‌ای از بین نرفت
- ancestry: `381cad4` دقیقاً پدر زنجیره‌ی repair است → ادغام بدون هیچ conflict

## ۲) کامیت‌های ادغام‌شده

| کامیت | پیام |
| --- | --- |
| [`ade1d85`](https://github.com/kiarash65/persian-graphic-designer/commit/ade1d85) | docs: FINAL_RELEASE_REPORT.md — honest PASS/NOT RUN/BLOCKED per test; refreshed QA evidence from final verification run |
| [`a6edf0c`](https://github.com/kiarash65/persian-graphic-designer/commit/a6edf0c) | fix+ci: quality-gate repairs, GitHub Actions rebuilt as real quality gates |
| [`5281cbb`](https://github.com/kiarash65/persian-graphic-designer/commit/5281cbb) | merge: integrate v3 repair branch into main |
| [`a7a6c44`](https://github.com/kiarash65/persian-graphic-designer/commit/a7a6c44) | docs: consolidated FULL_REPORT.md — every report/poster/design/test linked with exact GitHub URLs (223 branch links verified against the working tree) |
| [`4fbeacc`](https://github.com/kiarash65/persian-graphic-designer/commit/4fbeacc) | feat(M7-M9): 30-poster gallery + 10 manual Studio designs + honest v3 reports + local-only testing |
| [`c81b26c`](https://github.com/kiarash65/persian-graphic-designer/commit/c81b26c) | fix(M5+M6): font importer license gate; AntiAlgorithm --only isolation, reproducible --seed, Bezier roughening + local AA test suite |
| [`cea03af`](https://github.com/kiarash65/persian-graphic-designer/commit/cea03af) | feat(M2-M4): Manual Studio professional rebuild — English/LTR UI, 18/18 GUI tests green |
| [`d3f26d5`](https://github.com/kiarash65/persian-graphic-designer/commit/d3f26d5) | fix(M1): Windows launchers + local servers + honest environment tooling; remove GitHub Actions |

جمع: **8 کامیت** روی integration نسبت به main فعلی.

## ۳) حجم تغییرات و قابلیت‌های منتقل‌شده

- **2079 files changed, 26732 insertions(+), 1690 deletions(-)** (main → integration)
- گالری: 30 پوستر رندر واقعی + QA · طرح‌های دستی: 10 اثر با GUI واقعی
- Manual Studio بازسازی‌شده: UI انگلیسی LTR، تایپوگرافی FA/EN، لایه‌ها، ویرایش تصویر/فیلتر، رنگ/گرادیان/eyedropper، پل miniPaint و SVG-Edit، ۱۸ مولد الگو
- ویندوز: لانچرهای PS 5.1 (Start-Studio.ps1/.cmd) + سه سرور محلی (Node/Python/PS) + ابزارهای check/test/install/build
- Agent: اصلاحات AntiAlgorithm (--only، --seed قابل‌تکرار، بزیه roughening)، gate لایسنس فونت، دروازه‌ی import کاربر
- مستندات دو زبانه، REPAIR_AUDIT، LIMITATIONS، NEXT_ITERATION، FULL_REPORT، ATTRIBUTION
- **هیچ قابلیتی از main قبلی حذف نشد** — تنها حذفِ merge، workflow قدیمی ci.yml بود که در کامیت بعدی به‌صورت ۳ workflow واقعی بازسازی شد

## ۴) اصلاحات جدید در همین ادغام (یافته‌های دروازه‌ی کیفیت)

- **۲۰۵ ارجاع خراب در مستندات** اصلاح شد: GALLERY.md مسیرهای مطلق سندباکس + پیشوندهای غلط داشت (روی گیت‌هاب تصاویرش می‌شکست)؛ CONTRIBUTING/RTL_GUIDE به مسیرهای pre-v3 اشاره می‌کردند؛ ۴ سند پیشوند تکراری resources/resources داشتند (مسیر دوبار نوشته شده بود)
- `docs/ATTRIBUTION.md` ساخته شد (ارجاع MIT به mankidev/antialgorithm + ابزارهای vendored + فونت‌ها) — ارجاع به آن وجود داشت ولی فایل غایب بود
- `tools/qa/quality_gate.py`: لینک‌ها با سمنتیک file-relative گیت‌هاب + اسکن سکرت + فایل موقت + ساختار + توازن FA/EN
- **تشخیص ایمنی مهم:** wrapperهای ps1 کد خروج تست‌ها را propagate نمی‌کردند — یک pytest/GUI شکسته می‌توانست run سبز تولید کند. اکنون هر مرحله ثبت و `test-all.ps1` با exit غیرصفر شکست می‌دهد
- ۳ workflow Actions ساخته شد (بخش ۸) و YAML هر سه validate شد

## ۵) تست‌های اجراشده — نتایج واقعی (محلی، Linux sandbox)

| تست | نتیجه | وضعیت | شواهد |
| --- | --- | --- | --- |
| pytest unit+fonts | 21 passed | **PASS** | `tests/agent/reports` |
| pytest AntiAlgorithm | 5 passed | **PASS** | `tests/agent/antialgorithm` |
| RTL bidi رندرشده | 12 case رندر شد | **PASS** | `tests/agent/rtl` |
| Visual gate | 15/15 | **PASS** | `tests/agent/visual` |
| Font validation | 585 فایل / 95 خانواده | **PASS** | `agent/scripts/fonts/validate_fonts.py` |
| Poster QA | 30/30 | **PASS** | `examples/gallery/*/qa-report.json` |
| Studio GUI | 18/18، console errors: 0 | **PASS** | `tests/manual-studio/reports/gui-report.json` |
| Quality gate (لینک/سکرت/ساختار) | GREEN — 0 failure | **PASS** | `tools/qa/quality_gate.py` |

## ۶) تست‌های وابسته به ویندوز و گیت‌هاب — صادقانه

| مورد | وضعیت | توضیح دقیق |
| --- | --- | --- |
| لانچرها روی Windows Runner | **NOT RUN** | سندباکس لینوکسی است؛ اجرای واقعی فقط توسط workflow ویندوزی پس از push انجام می‌شود |
| Windows PowerShell 5.1 (اجرا) | **NOT RUN** | فقط syntax-review ممکن بود؛ parser gate در studio-windows-ci پوشش داده می‌شود |
| GitHub Actions (agent-ci) | **BLOCKED** | push ناممکن: هیچ اعتبارنامه‌ای در سندباکس نیست |
| GitHub Actions (studio-windows-ci) | **BLOCKED** | همان |
| GitHub Actions (quality-gate) | **BLOCKED** | همان؛ ولی معادل محلی آن (quality_gate.py) PASS است |
| ساخت PR | **BLOCKED** | gh CLI نصب نیست + push ناممکن |

**خروجی دقیق تلاش push:**

```text
fatal: could not read Username for 'https://github.com': No such device or address
```

## ۷) PR و SHA نهایی main

- لینک PR: **در انتظار push** — پس از انتشار برنچ، PR از `integration/v3-to-main` به `main` با همین عنوان ساخته می‌شود
- HEAD آماده‌ی ادغام (هنگام تولید): `ade1d85941ea9be1db98937a30ae5564b56293bf` — درخت = ادغام کامل v3 + همه‌ی اصلاحات؛ کامیت‌های بعدی فقط همین مستندات را تغییر می‌دهند
- SHA نهایی main: **پس از merge سبز شدن checkها** ثبت می‌شود — طبق مأموریت، merge را فقط پس از سبزی همه‌ی checkها انجام دهید

## ۸) GitHub Actions — طراحی شده و آماده‌ی اجرا

| Workflow | فایل | Runner | محتوا |
| --- | --- | --- | --- |
| agent-ci | `.github/workflows/agent-ci.yml` | ubuntu-latest | pytest unit+fonts+AA، RTL، visual، font validation، poster QA، sanity ساختار خروجی |
| studio-windows-ci | `.github/workflows/studio-windows-ci.yml` | windows-latest · `shell: powershell` (PS 5.1 واقعی) | گزارش محیط (fail روی FAIL)، parser gate روی همه‌ی .ps1، نصب playwright، smoke واقعی لانچر (`Start-Studio.ps1 -NoBrowser` + HTTP 200)، `test-all.ps1` کامل، assert روی gui-report |
| quality-gate | `.github/workflows/quality-gate.yml` | ubuntu-latest | `tools/qa/quality_gate.py` + sanity workflowها (بدون continue-on-error، با timeout) |

همه: triggerهای `pull_request→main` + `push→main` + `workflow_dispatch` · `permissions: contents: read` · timeout صریح · artifact در شکست · **هیچ continue-on-error مخفی‌کننده‌ای وجود ندارد** (gate خودش این را بررسی می‌کند).

لینک Runها: پس از push اینجا ثبت می‌شود — **BLOCKED** تا انتشار.

## ۹) مشکلات باقی‌مانده

1. **انتشار (push/PR/Actions):** فقط با اعتبارنامه‌ی گیت‌هاب از سمت شما ممکن است — یک دستور: `git push -u origin integration/v3-to-main`
2. **ادعای «تست‌شده روی PS 5.1»** تا اولین اجرای studio-windows-ci معتبر نیست (گزارش LIMITATIONS بخش E همچنان صادق است)
3. vendor/minipaint/CLAUDE.md ارجاع‌های upstream دارد که عمداً دست‌نخورده ماند (فایل ثالث)
4. مسیرهای runtime (`agent-output/`, `incoming/trash`) عمداً در مخزن نیستند و در gate allowlist شده‌اند

## ۱۰) وضعیت آمادگی برای Release

**NOT READY YET — آماده‌ی فنی، منتظر انتشار.**

همه‌ی گیت‌های قابل‌اجرا در این محیط سبزند (بخش ۵). سه گیت وابسته به گیت‌هاب (push، PR، سه workflow) و اجرای واقعی ویندوزی، پس از `git push -u origin integration/v3-to-main` و merge PR با checkهای سبز، به‌سرعت قابل تکمیل‌اند؛ سپس Release رسمی — طبق مأموریت — فقط با تأیید نهایی شما.

---

*تولید خودکار توسط `scripts/build_final_release_report.py` از git و لاگ‌های واقعی تست — ade1d85941ea*
