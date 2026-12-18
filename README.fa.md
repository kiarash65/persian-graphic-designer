# persian-graphic-designer

**دو محصول مستقل در یک مخزن متن‌باز** (English: [README.md](README.md)):

- **محصول A — ایجنت طراحی گرافیک AI**: سیستم اسکیل فارسی‌محور (۱۹ اسکیل، ۴۲ گرامر سبک، موتور AntiAlgorithm، فهرست فونت فارسی با مجوز تأییدشده، QA اسکرین‌شات‌محور) برای Claude Code و محیط‌های سازگار با GLM.
- **محصول B — استودیوی دستی**: ویرایشگر گرافیک مرورگریِ مستقل، آفلاین و **بدون هوش مصنوعی** — بوم، لایه‌ها، تایپوگرافی فارسی، کتابخانه دارایی، مولدهای الگو، miniPaint و SVG-Edit وندورشده. بدون LLM، بدون کلید API، بدون تلمتری. همیشه.

دو محصول فقط منابع غیر-AI را به اشتراک می‌گذارند (فونت/دارایی/متادیتا) و هرگز به هم متصل نیستند.

| ایجنت (محصول A) | استودیو (محصول B) |
| --- | --- |
| ![agent](examples/agent-generated/01-typography-poster/screenshot.png) | ![studio](tests/manual-studio/screenshots/06-project-reopened.png) |
| پوستر AntiAlgorithm: ![aa](examples/agent-generated/12-antialgorithm-poster/screenshot.png) | استودیو در کار — captures واقعی Playwright |

## ایجنت (محصول A)

فهم مسئله‌ی ارتباطی → حل بصری → تولید HTML/SVG قابل‌ویرایش → دیدن اسکرین‌شات واقعی → اصلاح. قواعد سخت: هیچ متن فارسی داخل تصویر AI؛ هیچ واقعیتِ ساخته‌ای (`【…】`)؛ RTL ساختاری؛ املای فارسی با کد؛ گزارش QA با خروجی خام ابزارها.

- **۱۹ اسکیل تخصصی** — پوستر، سوشال، اینفوگرافیک، نگارش فارسی، RTL، تایپوگرافی، برند، کارگردانی هنری، antialgorithm، svg-design، illustration، pattern-design، raster-editing، vector-editing، چاپ، فونت، نقد، تولید تصویر، هسته.
- **فهرست ۸۳ فونت** (۷۱ فارسی‌توان + ۱۲ مکمل لاتین) — OFL/GPL/Apache با فایل مجوز ضمیمه، راستی‌آزمایی پوشش فارسی، گالری، موتور جفت‌فونت، ایمپورت‌کننده فونت کاربر.
- **AntiAlgorithm** (اقتباس از mankidev/antialgorithm، MIT): seed، تاریخچه‌ی حرکت‌ها، roughening دست‌ساز، چک متن/کنتراست SVG. حالت‌های OFF/BALANCED/FULL.
- **۱۲ نمونه‌ی کامل** در `examples/agent-generated/` — شامل پوستر الگوی رویه‌ای و پوستر AntiAlgorithm با خط لوله‌ی کامل — هرکدام با brief و گزارش QA.

```bash
bash agent/scripts/setup.sh
python3 agent/scripts/render/render_design.py examples/agent-generated/01-typography-poster/design.html --out /tmp/poster.png --scale 2
```

راهنما: `docs/AGENT_GUIDE.md`. دستورها: `/poster` `/persian-poster` `/anti-algorithm` `/font-manager` `/design-review` …
وقتی کاربر پرسش بخواهد: دقیقاً پنج سؤال — اولی ثابت:
«می‌خواهی پوستر برخلاف الگوریتم‌ها و انتخاب‌های معمول طراحی شود؟»

## استودیوی دستی (محصول B)

```bash
python3 tools/serve.py    # → http://127.0.0.1:8077/manual-studio/
```

ویرایش بوم (fabric.js)، متن فارسی با کنترل جهت و فهرست فونت مشترک، شکل‌ها، تصویر/drag-drop، لایه‌ها، ویژگی‌ها، تراز، واگرد/ازنو، ذخیره/بازکردن پروژه (`.pgd.json`)، خروجی (PNG/JPG/WebP/SVG ویرایش‌پذیر/PDF)، کتابخانه دارایی با جستجوی fa/en (۲۸۱ مورد مجوزدار)، ۱۳ مولد الگوی بذرپذیر، و ویرایشگرهای وندورشده **miniPaint** (رستور) + **SVG-Edit** (وکتور). کاملاً آفلاین. راهنما: `docs/MANUAL_STUDIO_GUIDE.md`.

## تست‌ها (v0.1.0، همه سبز)

| مجموعه | نتیجه |
| --- | --- |
| pytest (یونیت+فونت) | ۲۱/۲۱ |
| کیس‌های استرس RTL رندرشده | ۱۲/۱۲ + بازبینی بصری |
| دروازه‌ی بصری نمونه‌ها | ۱۴/۱۴ فایل |
| GUI استودیو (Playwright) | ۱۵/۱۵ گام، صفر خطای کنسول |
| اعتبارسنجی کاتالوگ فونت | PASS |

## مستندات

ARCHITECTURE · IMPLEMENTATION_PLAN · REFERENCE_ANALYSIS · REFERENCE_FEATURE_MATRIX · REFERENCE_LICENSES · ASSET_LICENSES · AGENT_GUIDE · MANUAL_STUDIO_GUIDE · PERSIAN_WRITING · RTL_GUIDE · VISUAL_QA · SCREENSHOT_TESTING · FONT_CATALOG · FONT_INSTALLATION · CUSTOM_FONTS · INSTALLATION · ROADMAP · **LIMITATIONS** · **QUALITY_AND_GAPS** (خط پایه‌ی صادقانه)

## مجوزها

کد/اسکیل/مستندات: MIT. فونت‌ها و دارایی‌ها مجوز خودشان را دارند (OFL/GPL/Apache/CC) و عیناً ضمیمه شده‌اند — `docs/REFERENCE_LICENSES.md` و `docs/ASSET_LICENSES.md`. فونت‌های تجاری (ایران‌سنس، ایران‌یکان، دنا…) با وضعیت NOT_PERMITTED ثبت‌اند و هرگز بسته نمی‌شوند.
