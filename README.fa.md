# persian-graphic-designer

> **جعبه‌ابزار طراحی گرافیک فارسی — دو محصول در یک مخزن متن‌باز:**
> یک ایجنت هوش‌مصنوعی که فارسی فکر می‌کند، و یک استودیوی دستیِ کاملاً آفلاین برای کسانی که می‌خواهند خودشان طراحی کنند.

[![CI — quality gate](https://github.com/kiarash65/persian-graphic-designer/actions/workflows/quality-gate.yml/badge.svg)](https://github.com/kiarash65/persian-graphic-designer/actions/workflows/quality-gate.yml)
[![CI — agent](https://github.com/kiarash65/persian-graphic-designer/actions/workflows/agent-ci.yml/badge.svg)](https://github.com/kiarash65/persian-graphic-designer/actions/workflows/agent-ci.yml)
[![CI — studio (Windows)](https://github.com/kiarash65/persian-graphic-designer/actions/workflows/studio-windows-ci.yml/badge.svg)](https://github.com/kiarash65/persian-graphic-designer/actions/workflows/studio-windows-ci.yml)

🌐 **This page in English:** [README.md](README.md)

---

## 📦 داخل این مخزن چه چیزی هست؟

| | 🤖 محصول A — ایجنت طراحی AI | 🖌 محصول B — استودیوی دستی |
| --- | --- | --- |
| **چه چیزی است** | سیستم اسکیل فارسی‌محور که پوستر طراحی می‌کند و خروجی خودش را می‌بیند (QA اسکرین‌شات‌محور) | ویرایشگر گرافیک مرورگریِ مستقل با قالب‌های آماده‌ی فارسی |
| **هوش مصنوعی** | دارد — در Claude Code و محیط‌های سازگار با GLM اجرا می‌شود | **هیچ.** بدون LLM، بدون کلید API، بدون تلمتری — همیشه |
| **رابط** | خط تولید HTML/SVG + چک‌های خودکار طراحی | ویرایشگر فارسی/RTL؛ در هر مرورگر مدرن کار می‌کند |
| **نیاز به اینترنت** | فقط برای فراخوانی مدل | **هرگز — ۱۰۰٪ آفلاین**، همه‌چیز وندور شده |
| **مناسب برای** | تولید پوستر فارسیِ اصل در مقیاس | طراحی دستی و سریع، روی سیستم خودت |
| **اجرا** | [`agent/scripts/setup.sh`](agent/scripts/setup.sh) | [`python3 tools/serve.py`](tools/serve.py) |

دو محصول فقط منابع غیر-AI را به اشتراک می‌گذارند (فونت/دارایی/متادیتا) و هرگز به هم متصل نیستند.

## 🎯 اهداف پروژه — چرا این مخزن وجود دارد؟

1. **فارسی، اول و ساختاری.** تایپوگرافی فارسی از پایه RTL طراحی می‌شود — نه قالبِ لاتین با متنِ فارسیِ تزریقی. املای فارسی (نیم‌فاصله، ی/کِ فارسی، ،؟، ارقام فارسی) با کد تضمین می‌شود، نه با حسن‌نیت.
2. **زیباییِ قابل‌راستی‌آزمایی.** هر طرح باید از رندر واقعی Chromium بگذرد: کنتراستِ اندازه‌گیری‌شده از پیکسلِ واقعی، سرریز، برش، هم‌پوشانی متن و پوشش فونت (بدون مربعِ خالی). خروجیِ خام QA کنار هر نمونه ضمیمه است.
3. **طراحی بدون وابستگی به هوش مصنوعی.** استودیوی دستی ۱۰۰٪ آفلاین است — بدون LLM، بدون کلید API، بدون تلمتری — ویرایشگری حرفه‌ای برای کسانی که نمی‌توانند یا نمی‌خواهند از ابزارهای مولد استفاده کنند.
4. **مجوزِ صادقانه.** فقط فونت و دارایی با مجوزِ روشن ضمیمه می‌شود؛ خانواده‌های کلکسیون `PROVENANCE.txt` دارند؛ فونت‌های تجاری ثبت می‌شوند اما هرگز بسته نمی‌شوند.
5. **نمونه‌ی واقعی‌نما با برچسبِ صادقانه.** هر پوستر شبیه سفارشِ واقعی است ولی با برچسبِ «نمونه» و رویدادِ خیالی — هیچ واقعیتِ جعل‌شده‌ای، هرگز.

## 🚀 شروع سریع

**استودیوی دستی (فقط Python یا Node لازم دارد):**

```bash
python3 tools/serve.py    # → باز کن http://127.0.0.1:8077/manual-studio/
```

کاربر ویندوز: دابل‌کلیک روی `manual-studio/Start-Studio.ps1` (راهنما: [docs/WINDOWS_GUIDE_FA.md](docs/WINDOWS_GUIDE_FA.md) / [docs/WINDOWS_GUIDE_EN.md](docs/WINDOWS_GUIDE_EN.md)).

**ایجنت AI:**

```bash
bash agent/scripts/setup.sh
python3 agent/scripts/render/render_design.py examples/agent-generated/13-brutalist-typography/design.html --out /tmp/poster.png --scale 2
```

نصب در Claude Code / GLM: [docs/AGENT_GUIDE.md](docs/AGENT_GUIDE.md).

---

## 🎨 نمایشگاه — ۳۸ نمونه‌ی کامل، یک موتور

📖 **گالری کامل — همه‌ی نمونه‌های ایجنت + گالری ۳۰ پوستری:** [examples/GALLERY.md](examples/GALLERY.md)

هر پوستر زیر با موتور خودِ این مخزن ساخته شده و از چک خودکار طراحی می‌گذرد (ابعاد، فونت، سرریز، برش، هم‌پوشانی، کنتراست) — گزارش خام کنار هر طرح است.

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

### موجِ تازه (۲۱–۳۰) — پوسترهای رویداد با حسِ سفارشِ واقعی

ده ترکیبِ کاملِ پوسترِ رویداد: برای هر پوستر یک شکلِ هندسیِ قهرمان، فونتِ نمایشیِ هم‌خانواده با موضوع، پالتِ سه‌رنگِ کنترل‌شده و چیپ‌های اطلاعاتیِ خوانا — همه از چکِ کنتراستِ پیکسل‌واقعی می‌گذرند.

| | |
| --- | --- |
| **آوازِ کوچه · شبِ جاز (۲۱)** — صفحه‌ی گرامافون، موجِ صدا، بلیتِ چرخیده — Lalezar + Estedad توخالی | **باغِ چهارباغ · هفته‌ی باغ (۲۲)** — نقشه‌ی SVGِ چهارباغ + تیترِ نستعلیق Gulzar |
| ![jazz](examples/agent-generated/21-jazz-night/screenshot.png) | ![garden](examples/agent-generated/22-persian-garden/screenshot.png) |
| **سینما پارس · سینمای رترو (۲۳)** — تابشِ خورشید، نوارِ فیلمِ عمودی، هافتون — B Titr | **شبِ دربی · مسابقه (۲۴)** — چمنِ نوارنوار، تیترِ ۱۶۸px، توپِ SVG، کارتِ نتیجه |
| ![cinema](examples/agent-generated/23-retro-cinema/screenshot.png) | ![derby](examples/agent-generated/24-derby-night/screenshot.png) |
| **کویرِ لوت · سفرِ رترو (۲۹)** — خورشیدِ حلقه‌دار، پنج موجِ ماسه، خطِ نقطه‌چینِ کاروان | **هک‌آتهونِ تهران · رویداد تِک (۳۰)** — هاله‌های نئون، شبکه، کارتِ برنامه، تیترِ گرادیانی |
| ![desert](examples/agent-generated/29-desert-lut/screenshot.png) | ![hack](examples/agent-generated/30-hackathon/screenshot.png) |

→ هر ده نمونه — از جمله هفته‌ی کتاب (۲۵)، شبِ تار (۲۶)، کافه‌ی شعر (۲۷) و بازارِ بزرگ (۲۸): [examples/GALLERY.md](examples/GALLERY.md)

### محصولات چاپی (۳۱–۳۸) — کارت ویزیت، بنر، لیبل، بَج رویداد

چهار نوعِ محصولِ واقعی با انضباطِ تولید: مقیاسِ تایپ بر اساس **فاصله‌ی دید**،
bleed و خطِ برش در کارت‌ها، فیلدهایِ اجباریِ قانونیِ لیبلِ غذاییِ ایران با
جای‌نگهدارِ صادقانه‌ی «【…】»، و نوارِ رنگِ نقش در بَج‌ها. رفتارِ ایجنت هم ارتقا
یافت: **اوّل سؤال می‌پرسد** (هدف، مخاطب و سطحِ آزادیِ عمل) مگر درخواستِ کاملاً
روشن باشد، فکرِ مارکتینگ می‌کند، و هر تحویل را با «ارزیابیِ صادقانه» (چه چیزی
کم دارد / اضافه دارد) می‌بندد (`references/engagement/CLARIFY_PROTOCOL.md`).

| | |
| --- | --- |
| **کارت ویزیت استودیو طراوت (۳۱)** — ۸۵×۴۸mm @300dpi با bleed و خطِ برش | **رول‌آپ جشنواره (۳۳)** — ۸۵×۲۰۰cm، فاصله‌ی دید ۱٫۵–۳ متر |
| ![card](examples/agent-generated/31-business-card-studio/screenshot.png) | ![rollup](examples/agent-generated/33-rollup-festival/screenshot.png) |
| **لیبل عسل ماهور (۳۵)** — لیبلِ غذاییِ ۸۰×۱۲۰mm با فیلدهای قانونی | **بَج سخنران (۳۷)** — بَجِ ۹۰×۱۲۰mm با نوارِ نقش و QR |
| ![label](examples/agent-generated/35-honey-label/screenshot.png) | ![badge](examples/agent-generated/37-badge-speaker/screenshot.png) |

→ هر هشت نمونه — از جمله کارتِ وفاداریِ کافه (۳۲)، بنرِ خیابانی (۳۴)، برگِ برچسب (۳۶) و بَجِ داوطلب (۳۸): [examples/GALLERY.md](examples/GALLERY.md)

| ایجنت (محصول A) | استودیو (محصول B) |
| --- | --- |
| ![agent](examples/agent-generated/01-typography-poster/screenshot.png) | ![studio](tests/manual-studio/screenshots/06-project-reopened.png) |
| پوستر AntiAlgorithm: ![aa](examples/agent-generated/12-antialgorithm-poster/screenshot.png) | استودیو در کار — captures واقعی Playwright |

---

## 🤖 ایجنت طراحی AI (محصول A)

فهم مسئله‌ی ارتباطی → حل بصری → تولید HTML/SVG قابل‌ویرایش → دیدن اسکرین‌شات واقعی → اصلاح. قواعد سخت: هیچ متن فارسی داخل تصویر AI؛ هیچ واقعیتِ ساخته‌ای (`【…】`)؛ RTL ساختاری؛ املای فارسی با کد؛ گزارش QA با خروجی خام ابزارها.

- **۲۰ اسکیل تخصصی** — پوستر، محصول (کارت/بنر/لیبل/بَج)، سوشال، اینفوگرافیک، نگارش فارسی، RTL، تایپوگرافی، برند، کارگردانی هنری، antialgorithm، svg-design، illustration، pattern-design، raster-editing، vector-editing، چاپ، فونت، نقد، تولید تصویر، هسته.
- **کاتالوگ ۴۳۰ خانواده فونت** (۱٬۰۷۶ فایل): ۷۱ خانواده OFL/GPL/Apache با فایل مجوز + ۳۳۵ خانواده کلکسیون کاربر با `PROVENANCE.txt` صادقانه — راستی‌آزمایی پوشش فارسیِ تک‌فایل، گالری، موتور جفت‌فونت، ایمپورت‌کننده فونت کاربر.
- **AntiAlgorithm** (اقتباس از mankidev/antialgorithm، MIT — [docs/ATTRIBUTION.md](docs/ATTRIBUTION.md)): seed، تاریخچه‌ی حرکت‌ها، roughening دست‌ساز، چک متن/کنتراست SVG. حالت‌های OFF / BALANCED / FULL.
- **۳۸ نمونه‌ی کامل** در `examples/agent-generated/` — هرکدام با brief و گزارش خام QA.

**دستورها:** `/poster` · `/persian-poster` · `/anti-algorithm` · `/font-manager` · `/design-review`
درخواستِ مبهم → ۳ تا ۵ سؤال در یک پیام — دو سؤالِ ثابت (ضدالگوریتم + سطحِ
آزادی عمل) و بقیه‌ی پویا؛ برiefِ کامل یا «سؤال نپرس» → بدونِ پرسش با فرض‌های
اعلام‌شده. سؤالِ ثابتِ اول:
«می‌خواهی پوستر برخلاف الگوریتم‌ها و انتخاب‌های معمول طراحی شود؟»

---

## 🖌 استودیوی دستی (محصول B) — طراحیِ دستی، کاملاً آفلاین

کاتالوگ قالب‌ها: **۲۳ پلت آماده‌ی فارسی** با پیش‌نمایش رندر زنده، چیپ دسته‌ها و جست‌وجوی لحظه‌ای:

![استودیو v2 — کاتالوگ قالب با پیش‌نمایش رندر زنده](tests/manual-studio/screenshots/10-templates-v2-dialog.png)

با یک کلیک یک طراحی کامل و کاملاً ویرایش‌پذیر بارگذاری می‌شود — اینجا کارت ویزیت مدرن روی سند ۹×۵ سانتی‌متر ۳۰۰dpi:

![استودیو v2 — کارت ویزیت بارگذاری‌شده](tests/manual-studio/screenshots/11-card-modern-loaded.png)

| حوزه | چه چیزی می‌گیرید |
| --- | --- |
| **پلت‌های آماده** | **۲۳ قالب فارسی در ۵ دسته**: پوستر (۱۱) · پست مربعی شبکه‌ی اجتماعی (۴) · استوری/ریلز (۳) · کارت ویزیت ۹×۵cm (۲) · بنر و کاور وب (۳). هر قالب اندازه‌ی سند خودش را می‌سازد و به‌صورت لایه‌های کاملاً ویرایش‌پذیر می‌نشیند |
| **مرورگر قالب** | پیش‌نمایش‌های رندر واقعی (از خود اشیای قالب، نه موکاپ)، چیپ دسته‌ها، جست‌وجوی لحظه‌ای |
| **متن فارسی** | ابزار متن RTL-محور با کنترل جهتِ تک‌شیء، **کاتالوگ ۴۱۸ خانواده فونت**، مدیر فونت جست‌وجوپذیر (اعمال روی انتخاب، چیپ دسته‌ها، پیش‌نمایش زنده) |
| **ویرایش** | جابه‌جایی/تغییر اندازه/چرخش/شیب/قرینه، **نشانه‌گیری لبه و مرکز با خط راهنمای زنده**، گروه/بازکردن گروه، تراز و توزیع، پنل لایه‌ها (نام‌گذاری، قفل، پنهان، جابه‌جایی با درگ)، کلیپ‌بورد داخلی (`Ctrl+C/X/V`)، تکثیر (`Ctrl+D`)، واگرد/ازنو |
| **دارایی و الگو** | ۲۸۱ دارایی گرافیکی مجوزدار با جست‌وجوی fa/en · ۱۳ مولد الگوی بذرپذیر (گره‌چینی، اسلیمی، هافتون…) |
| **رستری و وکتور** | **miniPaint** وندورشده (رفت‌وبرگشت تصویر) + **SVG-Edit** (ویرایش وکتور) |
| **پرونده و خروجی** | ذخیره/بازکردن `.pgd.json` (قابل‌ویرایش می‌ماند) · خروجی PNG 1x/2x/3x، JPG، WebP، SVG ویرایش‌پذیر، PDF |
| **حریم خصوصی** | ۱۰۰٪ آفلاین. بدون LLM، بدون کلید API، بدون تلمتری — همیشه |

**میان‌برهای پرکاربرد:** ابزارها `V/T/R/O` · کلیپ‌بورد `Ctrl+C/X/V` · تکثیر `Ctrl+D` · گروه `Ctrl+G` · جای‌گیری `Ctrl+0` / اندازه‌ی واقعی `Ctrl+1` · زوم `+ / −` · جابه‌جایی لایه `Ctrl+] / Ctrl+[` · منوی زمینه با کلیک راست.

راهنمای کامل: [docs/MANUAL_STUDIO_GUIDE.md](docs/MANUAL_STUDIO_GUIDE.md).

---

## ✅ تست‌ها — همه سبز، با CI روی هر push تضمین می‌شوند

| مجموعه | نتیجه |
| --- | --- |
| pytest (یونیت + فونت) | ۲۱/۲۱ |
| کیس‌های استرس RTL رندرشده | ۱۲/۱۲ + بازبینی بصری |
| دروازه‌ی بصری (طراحی + املا + RTL روی همه‌ی نمونه‌ها، با کاروسل) | ۴۱/۴۱ چک |
| QA پوسترها (گالری + همه‌ی نمونه‌های ایجنت با چک زنده) | ۶۶/۶۶ |
| **GUI استودیو** (Playwright با مرورگر واقعی، روی runner ویندوز هم) | **۲۱/۲۱ گام، صفر خطای کنسول** |
| اعتبارسنجی کاتالوگ فونت | PASS — ۱٬۰۷۶ فایل / ۴۳۰ خانواده |

---

## 📚 مستندات

| گروه | مستندات |
| --- | --- |
| **شروع** | [INSTALLATION](docs/INSTALLATION.md) · [LOCAL_TESTING](docs/LOCAL_TESTING.md) · [WINDOWS_GUIDE_FA](docs/WINDOWS_GUIDE_FA.md) · [WINDOWS_GUIDE_EN](docs/WINDOWS_GUIDE_EN.md) · [ROADMAP](docs/ROADMAP.md) |
| **معماری** | [ARCHITECTURE](docs/ARCHITECTURE.md) · [IMPLEMENTATION_PLAN](docs/IMPLEMENTATION_PLAN.md) · [REFERENCE_ANALYSIS](docs/REFERENCE_ANALYSIS.md) · [REFERENCE_FEATURE_MATRIX](docs/REFERENCE_FEATURE_MATRIX.md) · [FEATURE_ORIGIN_MAP](docs/FEATURE_ORIGIN_MAP.md) |
| **ایجنت (A)** | [AGENT_GUIDE](docs/AGENT_GUIDE.md) · [PERSIAN_WRITING](docs/PERSIAN_WRITING.md) · [RTL_GUIDE](docs/RTL_GUIDE.md) · [ATTRIBUTION](docs/ATTRIBUTION.md) |
| **استودیو (B)** | [MANUAL_STUDIO_GUIDE](docs/MANUAL_STUDIO_GUIDE.md) · [MANUAL_STUDIO_ARCHITECTURE](docs/MANUAL_STUDIO_ARCHITECTURE.md) · [EXPORT_GUIDE](docs/EXPORT_GUIDE.md) · [ASSET_LIBRARY](docs/ASSET_LIBRARY.md) · [ADDITIONAL_TOOLS](docs/ADDITIONAL_TOOLS.md) |
| **فونت** | [FONT_CATALOG](docs/FONT_CATALOG.md) · [FONT_INSTALLATION](docs/FONT_INSTALLATION.md) · [CUSTOM_FONTS](docs/CUSTOM_FONTS.md) |
| **کیفیت و QA** | [VISUAL_QA](docs/VISUAL_QA.md) · [SCREENSHOT_TESTING](docs/SCREENSHOT_TESTING.md) · [QUALITY_AND_GAPS](docs/QUALITY_AND_GAPS.md) (خط پایه‌ی صادقانه) · [LIMITATIONS](docs/LIMITATIONS.md) · [FULL_REPORT](docs/FULL_REPORT.md) · [FINAL_RELEASE_REPORT](docs/FINAL_RELEASE_REPORT.md) |
| **مجوزها** | [REFERENCE_LICENSES](docs/REFERENCE_LICENSES.md) · [ASSET_LICENSES](docs/ASSET_LICENSES.md) |

## ⚖️ مجوزها

کد، اسکیل‌ها و مستندات: **MIT**. فونت‌ها و دارایی‌ها مجوز خودشان را دارند (OFL/GPL/Apache/CC) و عیناً ضمیمه شده‌اند — مستندات مجوز در جدول بالا. ۳۳۵ خانواده‌ی کلکسیون با `PROVENANCE.txt` عرضه می‌شوند (منبع ثبت‌شده، بدون EULA جعلی)؛ فونت‌های تجاری (ایران‌سنس، ایران‌یکان، دنا…) با وضعیت `NOT_PERMITTED` ثبت‌اند و هرگز بسته نمی‌شوند.
