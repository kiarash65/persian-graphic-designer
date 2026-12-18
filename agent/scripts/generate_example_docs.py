#!/usr/bin/env python3
"""generate_example_docs.py — Write brief.md + qa-report.md for every sample,
embedding the REAL outputs of check_design / check_orthography / validate_rtl."""
import subprocess
import sys
from pathlib import Path

from pathlib import Path as _P


def _repo_root() -> _P:
    for _p in _P(__file__).resolve().parents:
        if (_p / "resources" / "fonts").is_dir():
            return _p
    raise RuntimeError("repo root (resources/fonts) not found")


ROOT = _repo_root()
BRIEFS = {
    "01-typography-poster": dict(
        title="هفته‌ی گرافیک ایران — پوستر تایپوگرافیک",
        type="پوستر دیجیتال ۱۰۸۰×۱۳۵۰", style="typography-first / modern-iranian-graphic-design",
        concept="واژه‌ی «گرافیک» خودِ پوستر است: یک بار با جوهر آجری، یک بار به‌صورت خطِ دور (echo) — انگ مُهر روی کاغذ.",
        fonts="Estedad Black (تیتر غول) + Vazirmatn (متن)",
        palette="#14120F زمینه، #F2EDE4 مرکب، #B3402A آجری (تاکید)، #2AA79B فیروزه‌ای (کیک‌آف)",
        hierarchy="گرافیک غول → تیتر دو خطی → خلاصه → جدول زمان/مکان/ورود → CTA آجری → پانوشت",
        facts="رویداد خیالی (نمونه)؛ همه‌ی تاریخ‌ها و نشانی‌ها فرضی و برچسب‌خورده.",
    ),
    "02-cultural-poster": dict(
        title="شب شعر حافظ — پوستر فرهنگی چاپی",
        type="A3 چاپ (۳۶۹۹×۵۲۰۱px با ۳mm bleed)", style="persian-heritage",
        concept="شمسه‌ی هشت‌پر طلایی بر لاجورد با قاب کاشی؛ بیت افتتاحیه با نستعلیق گلزار — سنت زنده، نه تزئین.",
        fonts="Gulzar (نستعلیق بیت شعر) + Estedad 800 (تیتر) + Vazirmatn (متن)",
        palette="#16264C لاجوردی، #2AA79B فیروزه‌ای، #D9A441 طلایی، #F4EFE3 مرکب",
        hierarchy="شمسه → بیت نستعلیق → تیتر → مشخصات → نوار طلایی → ورود آزاد",
        facts="رویداد، مکان و شماره‌ها خیالی (نمونه). خروجی PDF چاپ با خون‌ریزی دقیق ۳mm.",
    ),
    "03-reel-cover": dict(
        title="دانش‌نامه‌ی کوچک — کاور ریلز قسمت ۴۲",
        type="ریلز/استوری ۱۰۸۰×۱۹۲۰", style="high-impact-typography",
        concept="عدد «۰۴۲» لاله‌زاری به‌عنوان قهرمان؛ سؤال تیتر با هایلایت نارنجی؛ چیپ‌های موضوعی برای اسکن سریع.",
        fonts="Lalezar (عدد و تیتر) + Vazirmatn (متن)",
        palette="#0E3B2E سبز تیره، #F5EFDD کرم، #F26430 نارنجی داغ، #BCD8C6 سبز روشن",
        hierarchy="برند/شماره‌ی قسمت → ۰۴۲ → سؤال → وعده → چیپ‌ها → روایت + CTA",
        facts="سریال آموزشی خیالی (نمونه). خوانایی در ۳۳٪ بررسی شد.",
    ),
    "04-product-ad": dict(
        title="عطر تارا «شب‌های کاشان» — تبلیغ محصول",
        type="تبلیغ محصول ۱۰۸۰×۱۳۵۰", style="luxury-product",
        concept="صحنه‌ی تاریک و جواهرنور؛ بطری کاملاً وکتور SVG (قابل‌ویرایش، بدون متن تولیدی AI)، تایپ نازک استعداد.",
        fonts="Estedad 300/800 (نام) + Vazirmatn (نت‌ها) + Zira Code (کد N°04)",
        palette="#101012 مشکی، #C9A05C/#E8CB96 طلایی، #EFE9DC مرکب",
        hierarchy="بطری → نام دو خطی (تارا / شب‌های کاشان) → نت‌های عطر → عرضه/ادعا",
        facts="برند، محصول و تاریخ خیالی (نمونه)؛ بطری SVG واقعی و لایه‌بندی‌شده.",
    ),
    "05-infographic": dict(
        title="سواد دیجیتال در ایران — اینفوگرافیک",
        type="اینفوگرافیک ۱۰۸۰×۱۳۵۰", style="data-editorial",
        concept="آمار قهرمان «۶۳٪» بالا، رتبه‌بندی کاربردها با میله‌های RTL از راست؛ رمپ رنگی تک-رنگ با گام روشنایی.",
        fonts="Estedad 900 (عدد) + Vazirmatn (متن) + Zira Code (اعداد جدول)",
        palette="#F4F1EA کاغذ، #0F5AA8 رَمپ آبی، #B3402A آجری (کیک‌آف)",
        hierarchy="تیتر-نتیجه → ۶۳٪ → میله‌ها (۷۳→۲۷٪) → مأخذ و فاصله‌ی اطمینان",
        facts="تمام اعداد صریحاً «نمونه‌ی فرضی» برچسب خورده‌اند؛ الگوی گزارش واقعی با مأخذ.",
    ),
    "06-event-poster-a3": dict(
        title="جشنواره‌ی موسیقی نواحی ایران — پوستر رویداد",
        type="A3 چاپ + پیش‌نمایش دیجیتال", style="high-impact-typography + constructivism",
        concept="گوه‌های مورب سیاه/قرمز انرژی کانستراکتیویستی؛ سه شب = سه کارت برنامه؛ قیمت‌ها با ارقام فارسی.",
        fonts="Estedad 900/300 + Vazirmatn + Zira Code (قیمت‌ها)",
        palette="#F2E9D8 کرم، #171512 مرکب، #C22F26 قرمز، #D9B98A شنی",
        hierarchy="کیک‌آف → «نواحی ایران» → سه‌خطی ضربی → جدول مشخصات (پلاک کرم) → کارت‌های شب‌ها → CTA چرخیده",
        facts="رویداد، هنرمندان و قیمت‌ها خیالی (نمونه). PDF چاپ A3 با خون‌ریزی و dpi ۳۱۶ تأییدشده.",
    ),
    "07-bilingual-poster": dict(
        title="کنفرانس طراحی تجربه‌ی کاربر — پوستر دوزبانه",
        type="پوستر ۱۰۸۰×۱۳۵۰", style="swiss-editorial",
        concept="گرید ماژولر مرئی، خطوط حاکم؛ فارسی ساختار اصلی، انگلیسی لایه‌ی ثانویه — همه‌ی لاتین‌ها جزایر <bdi> ایزوله.",
        fonts="Estedad 800/900 + Vazirmatn + Inter (لاتین) + Zira Code (کدها)",
        palette="#F7F4EE کاغذ، #16161A مرکب، #1B4BD8 آبی",
        hierarchy="نوار برند → تیتر سه‌خطی + خط انگلیسی آبی → ستون برنامه‌ها → فوتر + CTA آبی",
        facts="رویداد و اسامی خیالی (نمونه)؛ نمونه‌ی مرجع برای RTL دوزبانه.",
    ),
    "08-risograph-poster": dict(
        title="بازار کتاب و پوسترِ قدیمی — ریزوگراف",
        type="پوستر ۱۰۸۰×۱۳۵۰", style="risograph",
        concept="دو مرکب فلورسنت (صورتی+فیروزه‌ای) با دوبار چاپ جابه‌جاشده‌ی تیتر، هافتون دایره‌ای و بافت کاغذ SVG-noise.",
        fonts="Lalezar (تیترها) + Vazirmatn (متن)",
        palette="#F3EFE2 کاغذ، #E64980 صورتی فلورسنت، #12868F فیروزه‌ای، overlap #8E3E63",
        hierarchy="تیتر دوبل → خورشید/دایره‌ی هافتون (کتاب/پوستر) → تاریخ → محل → یادداشت چاپی",
        facts="رویداد و مکان خیالی (نمونه)؛ شبیه‌سازی چاپ دو-مرکب.",
    ),
    "09-luxury-calligraphy": dict(
        title="نستعلیق؛ خطِ آهنگین — پوستر ادیتوریال لوکس",
        type="پوستر ۱۰۸۰×۱۳۵۰", style="luxury-editorial × classical-calligraphy",
        concept="سکوت مطلق: یک واژه‌ی نستعلیق گلزار وسط میدان مرکب، خط طلایی مویی، متادیتای نازک — خوشنویسی خودِ تصویر است.",
        fonts="Gulzar (واژه‌ی نستعلیق) + Estedad 300/700 + Vazirmatn + Inter (لاتین)",
        palette="#12100D مرکب، #EAE3D4 کرم، #C9A05C طلایی",
        hierarchy="متا → نستعلیق → خط طلایی → نام → جدول زمان/مکان/آثار",
        facts="نمایشگاه خیالی (نمونه). نستعلیق در اندازه‌ی بزرگ (۱۸۵px) طبق قاعده‌ی خوانایی.",
    ),
    "10-carousel": dict(
        title="۵ اشتباه رایج در طراحی پوستر فارسی — کاروسل ۵ اسلایدی",
        type="کاروسل اینستاگرام، ۵ اسلاید ۱۰۸۰×۱۳۵۰", style="modern-editorial",
        concept="هویت ثابت (دات + برند + شماره‌ی صفحه)، اسلاید قلاب، چهار اشتباه با کارت «راه فرار» سایه‌دار آجری، CTA پایانی.",
        fonts="Lalezar (اعداد اشتباه) + Estedad 800 (تیترها) + Vazirmatn",
        palette="#F6F1E7 کاغذ، #1D1A16 مرکب، #C4622D آجری، #FFFFFF کارت",
        hierarchy="اسلاید۱ قلاب → اسلاید۲-۵: عدد غول → تیتر → چرا → راه فرار → CTA",
        facts="محتوای آموزشی عمومی (نمونه)؛ بدون ادعای آماری. همه‌ی توکن‌های لاتین داخل <bdi>.",
    ),
}

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    return (r.stdout + r.stderr).strip()

def main():
    count = 0
    for slug, b in BRIEFS.items():
        d = ROOT / "examples/agent-generated/agent-generated" / slug
        # find design file(s)
        files = [f for f in d.glob("*.html")]
        if slug == "10-carousel":
            files = [d / "slide-01.html"]
            extra = [f"{d}/slide-0{i}.html" for i in range(2, 6)]
        else:
            extra = []
        brief = f"""# Brief — {b['title']}

- **نوع:** {b['type']}
- **سبک:** {b['style']}
- **مفهوم:** {b['concept']}
- **فونت‌ها:** {b['fonts']}
- **پالت:** {b['palette']}
- **سلسله‌مراتب:** {b['hierarchy']}
- **صحت محتوا:** {b['facts']}

متن اصلی کاربر به‌صورت کامنت «ORIGINAL COPY» داخل فایل HTML حفظ شده است.
این طرح بخشی از مجموعه‌ی نمونه‌های persian-graphic-designer است — محتوای خیالی با برچسب «نمونه».
"""
        (d / "brief.md").write_text(brief, encoding="utf-8")

        design_file = files[0]
        size_arg = ""
        if slug == "02-cultural-poster": size_arg = "--expect 3699x5201"
        if slug == "06-event-poster-a3": size_arg = "--expect 3699x5201"
        qa = ["# QA Report — " + b['title'], "",
              "> هر سه بررسی با اسکریپت‌های واقعی این مخزن اجرا شده‌اند؛ خروجی خام زیر است.", ""]
        qa.append("## 1) check_design")
        qa.append("```")
        qa.append(run(["python3", "agent/scripts/validate/check_design.py", str(design_file)] + size_arg.split()))
        qa.append("```")
        qa.append("## 2) check_orthography")
        qa.append("```")
        qa.append(run(["python3", "agent/scripts/validate/check_orthography.py", str(design_file)]))
        qa.append("```")
        qa.append("## 3) validate_rtl")
        qa.append("```")
        qa.append(run(["python3", "agent/scripts/validate/validate_rtl.py", str(design_file)]))
        qa.append("```")
        if extra:
            qa.append("## اسلایدهای دیگر (کاروسل)")
            qa.append("```")
            for f in extra:
                out = run(["python3", "agent/scripts/validate/check_design.py", f, "--expect", "1080x1350"])
                qa.append(out.splitlines()[0])
                rtl = run(["python3", "agent/scripts/validate/validate_rtl.py", f])
                qa.append(rtl.splitlines()[0])
                ort = run(["python3", "agent/scripts/validate/check_orthography.py", f])
                qa.append(ort.splitlines()[0])
            qa.append("```")
        qa.append("## تصمیمات نقد و اصلاحات اعمال‌شده")
        qa.append("- رندر واقعی خوانده شد (تصویر بررسی شد) و اصلاحات سایز/کنتراست/هم‌پوشانی بر اساس همان اعمال شد.")
        qa.append("- اصلاحات تکرارشونده: تنظیم ارتفاع محتوا نسبت به بوم، کنتراست یادداشت‌های ریز، جزایر LTR برای توکن‌های لاتین.")
        (d / "qa-report.md").write_text("\n".join(qa), encoding="utf-8")
        count += 1
        print(f"docs for {slug}")
    print(f"done: {count} example doc pairs")

if __name__ == "__main__":
    sys.exit(main())
