# گزارش نهایی انتشار — v0.4.0: QA نمونه‌های محصول، گیتِ مشاورِ مکانیکی، مستنداتِ هم‌راستا با واقعیت (PR #7)

تاریخ: 2026-12-20 · شاخه: `fix/product-samples-qa` → PR #7 → merge commit
`395c994ed00fc947d0fde76dc3cda81cb4fc060b` · tag/release: **v0.4.0**

> هر نتیجه در این گزارش از خروجی واقعی ابزارها/API گیت‌هاب است؛ هیچ تستِ اجرانشده PASS اعلام نشده. گزارشِ نسخه‌ی قبلی: `docs/FINAL_RELEASE_REPORT.md` (v0.3.0).

## ۱) شواهدِ بکاپ (فاز ۰ — قبل از هر تغییر روی main)

| گام | شاهد |
| --- | --- |
| رأسِ main قبل از تغییر | `528e8b6aea00f50d98a092eaae64eb05e62a32cc` |
| ریپوی خصوصیِ بکاپ | `kiarash65/persian-graphic-designer-backup` — API: `private: True` |
| تطبیق refها | heads+tags یکسان (۱۱ ref)؛ `refs/heads/main` یکسان در هر دو |
| Mirror محلی | `pgd-backup.git` — ۹ heads، ۳ tags، ۷ pull-ref |
| Bundle | `/home/z/my-project/pgd-main-backup-20261220.bundle` (90,219,984 bytes) |
| Tag بکاپ | `backup-pre-product-types-20261220` روی `528e8b6` در origin |
| محدودیتِ ثبت‌شده | `refs/pull/*` را GitHub قبول نمی‌کند (hidden ref)؛ commitهای PR داخل branchها و در mirror/bundle محلی کامل‌اند |
| بازیابی‌پذیری | `git diff backup-pre-product-types-20261220..main --stat` → **۱۳۷ فایل، +۳۷۰۹/−۹۲** (دلتای کاملِ v0.4.0) ✓ |

## ۲) ایرادهای اصلاح‌شده — قبل/بعد (همه با بازبینیِ چشمی)

| # | ایراد | قبل / بعد |
| --- | --- | --- |
| ۳۵ | چیپِ «وزنِ خالص» دوخطی روی جدول؛ ردیفِ «ساختِ ایران» زیرِ بارکد | `35-honey-label-{before,after}.png` — چیپ تک‌خط (۴۲۰px/۴۶px)، ۵ ردیف کامل، بارکدِ جدا |
| ۳۶ | سه دایره با هم‌پوشانی ۷۰px (مراکز ۵۰۲ < قطر ۵۷۲)؛ پایینِ ورق خالی | `36-sticker-sheet-{before,after}.png` — Ø۴۵mm با ریاضیاتِ جای‌گیری (۳×۵۹۱=۱۷۷۳px > ۱۷۷۲px)، مراکز ۵۷۵px، عمودچین؛ مستند در `brief.md` |
| ۳۱ | `taravat.studio` از پنل سبز بیرون (نشانگرِ منطقی با `direction:ltr` به چپ نگاشت می‌شد)؛ یتیمِ «تزئین» | `31-business-card-studio-{before,after}.png` — حذفِ flip جهت؛ شعار ۲+۲ |
| ۳۳ | یتیمِ «دانش» در هدر؛ خطِ «دبیرخانه» چسبیده به بلوکِ CTA (۰٫۱۵) | `33-rollup-festival-{before,after}.png` — هدر ۲+۲؛ فوتر با فاصله‌ی متریک‌امن |
| ۲۴ | تایپوی «لیستِ شهر» → «لیگِ شهر» (کشفِ دورِ مشاور) | اصلاحِ سورس در commit فاز ۴ |
| Studio | `label-honey` (تیتر دوخطی روی tagline، چیپ تنگ)؛ `sticker-trio` (همان هم‌پوشانی؛ متن‌های شکسته) | `studio-*.png` (۱۷ shot) — بازسازی هم‌تراز؛ هارنس: `scripts/studio_template_shots.py` |

بازبینیِ چشمیِ ۳۲/۳۴/۳۷/۳۸: سالم. سه «مظنونِ» املایی (تهران/پژوهشگاه/شیفت) و ترتیبِ پانچِ RTL در ۳۲ با سورس و crop راستی‌آزمایی و رد شد — ثبت در consultant-reviewها.

## ۳) چک‌های جدید QA + negative testها (فاز ۳)

`check_design.py` v2 — شش چک با دریچه‌های مستند (`data-qa-decor`, `data-qa-allow-overlap`, `data-single-line`, `data-field`, `data-label-check`):

۱. متن روی شکلِ توپر (مستطیلِ glyph؛ درون‌تایی مجاز) · ۲. بیرون‌زدگی از کانتینر (Range) · ۳. تداخلِ شکل‌های هم‌والد · ۴. شکستِ `data-single-line` · ۵. کلمه‌ی یتیم (فقط هشدار) · ۶. کامل‌بودن/دیده‌شدنِ فیلدهای قانونی لیبل

**Negative tests** — ۷ فیکسچر (`tests/agent/fixtures/qa-negative/`) + `test_qa_negative.py`:
هر فیکسچرِ معیوب با defectِ درست FAIL شد؛ clean PASS شد (خروجی واقعی در commit فاز ۳ و در لاگِ تست).

نمونه‌های برجسته‌شده توسط گیتِ جدید و درمان‌شان: ۳۳ (اصلاح واقعی) · ۱۸ و ۲۳ (`data-qa-decor`) · ۱۳ (`data-qa-allow-overlap` — بروتالیسم عمدی) · ۲۰ (grazing وابسته به متریک ویندوز؛ فاصله ۱۰→۲۲px).

## ۴) نقشِ مشاور (فاز ۴)

- `references/engagement/CONSULTANT_REVIEW.md`: قانونِ شواهد، 🔴/🟡/🟢، چک‌لیستِ محصولی، «بعدی چه؟»، صداقتِ حدس‌ها + مسیرِ برگشت، ممنوعیتِ تعارف، وظیفه‌ی هشدار در تضادها.
- **۳۸ فایل `consultant-review.md`** — یافته‌های واقعی (placeholderهای قانونیِ ۳۵ 🔴؛ تلفنِ ریزِ بنرِ ۳۴ در برابر «فاصله÷۵۰»؛ تناقضِ شماره/سال در ۱۷؛ تایپوی ۲۴؛ رکوردِ قبل/بعد).
- `check_consultant_review.py` + ۵ negative test؛ وصل به `agent-ci.yml` و `tools/windows/test-all.ps1`؛ `Test-All.ps1` حالا exit code را منتقل می‌کند.

## ۵) پروتکلِ پرسش (فاز ۵)

«دقیقاً پنج» و «حداکثر پنج» یکدست شد: **۳–۵ سؤال، دو ثابت (ضدالگوریتم + آزادی عمل)، ۱–۳ پویا**؛ حالتِ سریع برجسته. منطقِ قابل‌تست: `check_clarify_decision.py` + ۴ تستِ رفتاری.

## ۶) نتیجه‌ی تست‌ها (اعدادِ واقعی)

| گیت | نتیجه |
| --- | --- |
| Studio GUI (مرورگر واقعی) | **۲۱/۲۱** — ۰ خطای کنسول |
| pytest واحد | **۳۰/۳۰** |
| دروازه‌ی بصری (۴۱ فایل) | **۴۱/۴۱** |
| poster_qa | **۶۶/۶۶** |
| ارزیابی مشاور | **۳۸/۳۸** |
| فونت‌ها | **۱۰۷۶ فایل / ۴۳۰ خانواده** — PASS |
| RTL cases | رندر شد و بازبینی شد |
| CI branch head `ccde28e` | windows ✓ agent ✓ gate ✓ |
| CI main بعد از merge `395c994` | **windows ✓ agent ✓ gate ✓ — هر سه سبز** |
| Contact sheet | `tests/agent/screenshots/contact-sheet-final.png` — با چشم بازبینی شد (۱۵ کاشی: ۸ نمونه + ۷ قالب Studio) |

## ۷) merge و نسخه

PR #7 → merge commit `395c994…` به main (بدون هیچ force push)؛ release/tag **v0.4.0**؛ بازیابی از tagِ بکاپ تأیید شد (بند ۱).

## ۸) اجرا نشد / ناقص

- push of `refs/pull/*` به بکاپ — محدودیتِ hidden-ref گیت‌هاب (محتوا در branchها و mirror/bundle کامل است).
- gh CLI نصب نبود → همه‌ی عملیات با GitHub API مستقیم.
- تستِ رفتاریِ پروتکل با اجرای واقعی مدل — ممکن نبود؛ منطق به‌صورت pure-python پیاده و تست شد.
- ریپوی بکاپ عمداً «قبل» را نگه می‌دارد؛ همگام‌سازیِ بعدی با مالک.

## ۹) بعدی چه؟

1. [✓ انجام شد] run ویندوز روی main هم سبز شد — هر سه چکِ main سبزند.
2. [🟡] سیاستِ همگام‌سازیِ ریپوی بکاپ با main (هفتگی یا per-release).
3. [🟡] ارتقای «کلمه یتیم» از warning به defect پس از اعتبارِ بین‌پلتفرمی.
4. [🟢] اقتباس‌های ثبت‌شده از اکوسیستم: موکاپِ مرچ لیبل/بَج، PDF اندازه‌ی واقعی برای استیکر (`POSTER_PRINCIPLES.md` §12).
5. [🟢] پیوستِ contact sheet در release assets.
