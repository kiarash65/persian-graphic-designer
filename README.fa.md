# persian-graphic-designer

**دو محصول مستقل در یک مخزن متن‌باز** (English: [README.md](README.md)):

![CI — quality gate](https://github.com/kiarash65/persian-graphic-designer/actions/workflows/quality-gate.yml/badge.svg)

- **محصول A — ایجنت طراحی گرافیک AI**: سیستم اسکیل فارسی‌محور (۱۹ اسکیل، ۴۲ گرامر سبک، موتور AntiAlgorithm، کاتالوگ ۴۳۰ خانواده فونت تأییدشده، QA اسکرین‌شات‌محور) برای Claude Code و محیط‌های سازگار با GLM.
- **محصول B — استودیوی دستی**: ویرایشگر گرافیک مرورگریِ مستقل، آفلاین و **بدون هوش مصنوعی** — رابط فارسی/RTL، بوم، لایه‌ها، انتخاب‌گر ۴۱۸ فونت، قالب‌های آماده‌ی فارسی، کتابخانه دارایی، مولدهای الگو، miniPaint و SVG-Edit وندورشده. بدون LLM، بدون کلید API، بدون تلمتری. همیشه.

دو محصول فقط منابع غیر-AI را به اشتراک می‌گذارند (فونت/دارایی/متادیتا) و هرگز به هم متصل نیستند.

## 🎨 نمایشگاه — هشت سبک، یک موتور

📖 **گالری کامل — همه‌ی نمونه‌های ایجنت + گالری ۳۰ پوستری:** [examples/GALLERY.md](examples/GALLERY.md)

هر پوستر زیر با موتور خودِ این مخزن ساخته شده و از چک خودکار طراحی می‌گذرد
(ابعاد، فونت، سرریز، برش، هم‌پوشانی، کنتراست) — گزارش خام کنار هر طرح است.

| | |
| --- | --- |
| **۱۳ · بروتالیست تایپوگرافی** — شبکه‌ی سوئیسی + بلوک سرخ، Estedad Black | **۱۴ · شب‌های کد** — گره‌چینی سیمیِ نئون، سینت‌ویو تاریک |
| ![brutalist](examples/agent-generated/13-brutalist-typography/screenshot.png) | ![neon](examples/agent-generated/14-neon-nights/screenshot.png) |
| **۱۵ · هفت‌اورنگ** — نستعلیق لوکس، طلا بر زمرد (Gulzar) | **۱۶ · جشنواره فیلم کوتاه** — ممفیس پاپ + نوار فیلم (B Lotus) |
| ![nastaliq](examples/agent-generated/15-nastaliq-luxury/screenshot.png) | ![memphis](examples/agent-generated/16-memphis-pop/screenshot.png) |
| **۱۷ · فصلنامه طراحی** — جلد مجله‌ی ادیتوریال، سریف Markazi | **۱۸ · هفته دست‌ساز** — اینفوگرافیک ایزومتریک، مکعب CSS |
| ![editorial](examples/agent-generated/17-editorial-cover/screenshot.png) | ![iso](examples/agent-generated/18-isometric-week/screenshot.png) |
| **۱۹ · سیمفونی رنگ** — انتزاع گرادیانی + کارت‌های شیشه‌ای | **۲۰ · صدای خیابان** — ریزوگراف دو-مرکب، B Titr |
| ![gradient](examples/agent-generated/19-gradient-symphony/screenshot.png) | ![riso](examples/agent-generated/20-riso-voice/screenshot.png) |

| ایجنت (محصول A) | استودیو (محصول B) |
| --- | --- |
| ![agent](examples/agent-generated/01-typography-poster/screenshot.png) | ![studio](tests/manual-studio/screenshots/06-project-reopened.png) |
| پوستر AntiAlgorithm: ![aa](examples/agent-generated/12-antialgorithm-poster/screenshot.png) | استودیو در کار — captures واقعی Playwright |

## ایجنت (محصول A)

فهم مسئله‌ی ارتباطی → حل بصری → تولید HTML/SVG قابل‌ویرایش → دیدن اسکرین‌شات واقعی → اصلاح. قواعد سخت: هیچ متن فارسی داخل تصویر AI؛ هیچ واقعیتِ ساخته‌ای (`【…】`)؛ RTL ساختاری؛ املای فارسی با کد؛ گزارش QA با خروجی خام ابزارها.

- **۱۹ اسکیل تخصصی** — پوستر، سوشال، اینفوگرافیک، نگارش فارسی، RTL، تایپوگرافی، برند، کارگردانی هنری، antialgorithm، svg-design، illustration، pattern-design، raster-editing، vector-editing، چاپ، فونت، نقد، تولید تصویر، هسته.
- **کاتالوگ ۴۳۰ خانواده فونت** (۱٬۰۷۶ فایل؛ ۷۱ خانواده OFL/GPL/Apache با فایل مجوز + ۳۳۵ خانواده کلکسیون کاربر با `PROVENANCE.txt` صادقانه) — راستی‌آزمایی پوشش فارسیِ تک‌فایل، گالری، موتور جفت‌فونت، ایمپورت‌کننده فونت کاربر.
- **AntiAlgorithm** (اقتباس از mankidev/antialgorithm، MIT): seed، تاریخچه‌ی حرکت‌ها، roughening دست‌ساز، چک متن/کنتراست SVG. حالت‌های OFF/BALANCED/FULL.
- **۲۰ نمونه‌ی کامل** در `examples/agent-generated/` — از بروتالیست تایپوگرافی و گره‌چینی نئون تا نستعلیق لوکس و ریزوگراف — هرکدام با brief و گزارش خام QA.

```bash
bash agent/scripts/setup.sh
python3 agent/scripts/render/render_design.py examples/agent-generated/13-brutalist-typography/design.html --out /tmp/poster.png --scale 2
```

راهنما: `docs/AGENT_GUIDE.md`. دستورها: `/poster` `/persian-poster` `/anti-algorithm` `/font-manager` `/design-review` …
وقتی کاربر پرسش بخواهد: دقیقاً پنج سؤال — اولی ثابت:
«می‌خواهی پوستر برخلاف الگوریتم‌ها و انتخاب‌های معمول طراحی شود؟»

## استودیوی دستی (محصول B)

```bash
python3 tools/serve.py    # → http://127.0.0.1:8077/manual-studio/
```

**رابط فارسی/RTL** (منوها، پنل‌ها، دیالوگ‌ها، toastها)، ویرایش بوم (fabric.js)، **قالب‌های آماده‌ی فارسی** (۲۳ پلت در ۵ دسته — پوستر، پست شبکه‌ی اجتماعی، استوری/ریلز، کارت ویزیت، بنر وب — هر پلت به‌صورت لایه‌های کاملاً ویرایش‌پذیر روی بوم می‌نشیند؛ کاتالوگ با پیش‌نمایش رندر زنده، چیپ دسته‌ها و جست‌وجو)، متن فارسی با کنترل جهت روی **کاتالوگ ۴۱۸ فونت** با مدیر فونت جست‌وجوپذیر (اعمال روی انتخاب، چیپ دسته‌ها، پیش‌نمایش زنده)، شکل‌ها، تصویر/drag-drop، لایه‌ها، ویژگی‌ها، تراز، واگرد/ازنو، ذخیره/بازکردن پروژه (`.pgd.json`)، خروجی (PNG/JPG/WebP/SVG ویرایش‌پذیر/PDF)، کتابخانه دارایی با جستجوی fa/en (۲۸۱ مورد مجوزدار)، ۱۳ مولد الگوی بذرپذیر، و ویرایشگرهای وندورشده **miniPaint** (رستری) + **SVG-Edit** (وکتوری). کاملاً آفلاین. راهنما: `docs/MANUAL_STUDIO_GUIDE.md`.

## تست‌ها (همه سبز، با CI تضمین می‌شوند)

| مجموعه | نتیجه |
| --- | --- |
| pytest (یونیت+فونت) | ۲۱/۲۱ |
| کیس‌های استرس RTL رندرشده | ۱۲/۱۲ + بازبینی بصری |
| دروازه‌ی بصری نمونه‌ها | ۱۵/۱۵ چک |
| QA پوسترها (گالری + همه‌ی نمونه‌های ایجنت با چک زنده) | ۴۸/۴۸ |
| GUI استودیو (Playwright، روی runner ویندوز هم) | ۲۰/۲۰ گام، صفر خطای کنسول |
| اعتبارسنجی کاتالوگ فونت | PASS — ۱٬۰۷۶ فایل / ۴۳۰ خانواده |

## مستندات

ARCHITECTURE · IMPLEMENTATION_PLAN · REFERENCE_ANALYSIS · REFERENCE_FEATURE_MATRIX · REFERENCE_LICENSES · ASSET_LICENSES · AGENT_GUIDE · MANUAL_STUDIO_GUIDE · PERSIAN_WRITING · RTL_GUIDE · VISUAL_QA · SCREENSHOT_TESTING · FONT_CATALOG · FONT_INSTALLATION · CUSTOM_FONTS · INSTALLATION · ROADMAP · **LIMITATIONS** · **QUALITY_AND_GAPS** (خط پایه‌ی صادقانه)

## مجوزها

کد/اسکیل/مستندات: MIT. فونت‌ها و دارایی‌ها مجوز خودشان را دارند (OFL/GPL/Apache/CC) و عیناً ضمیمه شده‌اند — `docs/REFERENCE_LICENSES.md` و `docs/ASSET_LICENSES.md`. ۳۳۵ خانواده‌ی کلکسیون با `PROVENANCE.txt` عرضه می‌شوند (منبع ثبت‌شده، بدون EULA جعلی)؛ فونت‌های تجاری (ایران‌سنس، ایران‌یکان، دنا…) با وضعیت NOT_PERMITTED ثبت‌اند و هرگز بسته نمی‌شوند.
