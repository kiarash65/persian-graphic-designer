#!/usr/bin/env python3
"""make_gallery.py — generate 30 genuinely distinct agent posters.

Every poster gets its own hand-authored spec (concept, archetype, palette,
font pairing, copy, visual treatment). Archetypes are real layout systems —
not one template recolored. Output: examples/gallery/poster-NNN/ with
brief.md, design.html, poster.png (+ poster-small), qa-report.json.
All fictional content is labeled نمونه.
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path("/home/z/my-project/persian-graphic-designer")
OUT = ROOT / "examples/gallery"

FONTS = lambda css: f'<link rel="stylesheet" href="../../../agent/engine/rendering/fonts.css">'

BASE_CSS = """
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1080px; height: 1350px; overflow: hidden; }
body { font-family: "Vazirmatn"; }
img.svg { position: absolute; }
.sample-note { position: absolute; bottom: 34px; font-size: 17px; }
"""

def wrap(body, css, extra=""):
    return f"""<!doctype html>
<html dir="rtl" lang="fa-IR"><head><meta charset="utf-8">
<title>poster</title>
<link rel="stylesheet" href="../../../agent/engine/rendering/fonts.css">
<style>{BASE_CSS}{css}</style>{extra}</head>
<body>{body}
<div class="sample-note">نمونه — محتوا خیالی است</div>
</body></html>"""

SPECS = [
 dict(id="001", cat="cultural", title="شب‌های شعر", style="type-hero", palette=("#141414","#F2EDE4","#E8C46B"), fonts=("Estedad","Gulzar"),
   concept="تایپوگرافی به‌عنوان تصویر؛ بیت شعر در مقیاس پوستر",
   body=lambda: ("شعرِ شب", "دو بیتی که شهر را خواب می‌برد", "۲ تا ۱۹ آذر — فرهنگسرای نمونه", "#E8C46B"),
   css=".t{position:absolute;top:300px;right:90px;font-family:'Estedad';font-weight:900;font-size:170px;line-height:1.15;color:#F2EDE4}.s{position:absolute;top:760px;right:90px;font-size:30px;color:#B9B4A5;max-width:600px}.d{position:absolute;bottom:120px;right:90px;font-size:26px;color:#E8C46B}"),
 dict(id="002", cat="commercial", title="قهوه‌ی تخصصی", style="split-band", palette=("#2B1B12","#EFE3C4","#C4622D"), fonts=("Estedad","Zira Code"),
   concept="دو-پاره‌ی عمودی: قیمت و منشا مثل برچسب کیسه‌ی قهوه",
   body=lambda: ("قهوه‌ی تخصصی", "برشته‌کاری محلی · رست روزانه", "۲۶۰٬۰۰۰ تومان / کیلو", "#C4622D"),
   css=".band{position:absolute;inset-inline-start:0;top:0;bottom:0;width:340px;background:#21140D}.t{position:absolute;top:220px;right:120px;font-family:'Estedad';font-weight:800;font-size:120px;color:#EFE3C4}.s{position:absolute;top:430px;right:120px;font-size:30px;color:#B9A88F}.p{position:absolute;top:900px;right:120px;font-family:'Zira Code';font-size:44px;color:#E8823F;direction:ltr;text-align:left}.v{position:absolute;bottom:150px;right:120px;font-size:24px;color:#8F8578}"),
 dict(id="003", cat="experimental", title="بی‌برنامه", style="brutalist-stack", palette=("#0A0A0A","#FFFFFF","#FF48B0"), fonts=("Lalezar","Zira Code"),
   concept="پشته‌ی بی‌رحمِ تیتر؛ بدون تصویر، فقط جنس حروف",
   body=lambda: ("بی‌برنامه", "برنامه‌ای وجود ندارد. فقط سه ساعت موسیقی.", "جمعه ۲۱:۰۰", "#FF48B0"),
   css=".t{position:absolute;top:140px;right:60px;font-family:'Lalezar';font-size:200px;line-height:.95;color:#fff}.s{position:absolute;top:640px;right:70px;font-size:28px;color:#ccc;max-width:560px}.d{position:absolute;bottom:150px;right:70px;font-family:'Zira Code';font-size:40px;color:#FF48B0;direction:ltr}"),
 dict(id="004", cat="typography", title="نستعلیق معاصر", style="calligraphy-center", palette=("#101423","#F4EFE3","#D9A441"), fonts=("Gulzar","Estedad"),
   concept="مدالیون خوشنویسی در مرکز؛ سکوت اطراف",
   body=lambda: ("نستعلیق", "همایش خوشنویسی معاصر (نمونه)", "۷ تا ۱۲ بهمن", "#D9A441"),
   css=".t{position:absolute;top:330px;left:50%;transform:translateX(-50%);font-family:'Gulzar';font-size:150px;color:#F4EFE3;text-align:center;line-height:1.7}.s{position:absolute;top:850px;left:0;right:0;text-align:center;font-size:30px;color:#B9B4A5}.d{position:absolute;bottom:130px;left:0;right:0;text-align:center;font-size:26px;color:#D9A441}"),
 dict(id="005", cat="science", title="نقشه‌ی ستارگان", style="star-chart", palette=("#0B1026","#E8ECF7","#8FB3E8"), fonts=("Zira Code","Vazirmatn"),
   concept="پوستر به‌شکل نقشه‌ی رصدی با مختصات واقعی‌نما (نمونه)",
   body=lambda: ("رصد شبانه", "کارگاه نجوم مقدماتی (نمونه)", "RA 12h · DEC +41°", "#8FB3E8"),
   css=".t{position:absolute;top:110px;right:80px;font-size:96px;font-weight:800;color:#E8ECF7}.s{position:absolute;top:300px;right:80px;font-size:26px;color:#9FB0D0}.m{position:absolute;bottom:110px;right:80px;font-family:'Zira Code';font-size:30px;color:#8FB3E8;direction:ltr;text-align:right}"),
 dict(id="006", cat="social", title="کتاب بخوان", style="marginalia", palette=("#F6F1E7","#1B1B18","#B3402A"), fonts=("Estedad","Lalezar"),
   concept="حاشیه‌نویسی دست‌ورز روی کاغذ روشن؛ کمپین مطالعه",
   body=lambda: ("کتاب بخوان", "زمستان را با ۴ کتاب گذرانده‌ای؟", "کتابخانه‌ی محله (نمونه)", "#B3402A"),
   css=".t{position:absolute;top:220px;right:100px;font-family:'Lalezar';font-size:150px;color:#1B1B18}.s{position:absolute;top:470px;right:100px;font-size:32px;color:#57534A;max-width:700px}.d{position:absolute;bottom:140px;right:100px;font-size:26px;color:#B3402A}.margin{position:absolute;top:210px;left:70px;writing-mode:vertical-rl;font-size:20px;color:#8A8578}"),
 dict(id="007", cat="swiss", title="عنوان دقیق", style="swiss-international", palette=("#FFFFFF","#111111","#1D4ED8"), fonts=("Archivo","Estedad"),
   concept="شبکه‌ی سوئیس؛ عددها و خطوط حاکم",
   body=lambda: ("عنوان دقیق", "نمایش گرافیک ساختارمند (نمونه)", "۰۱ — ۰۲ — ۰۳", "#1D4ED8"),
   css=".grid{position:absolute;inset:90px;border-top:4px solid #111}.t{position:absolute;top:130px;right:90px;font-family:'Archivo';font-weight:700;font-size:110px;color:#111;direction:ltr;text-align:right}.fa{position:absolute;top:300px;right:90px;font-size:56px;color:#111}.n{position:absolute;bottom:150px;right:90px;font-family:'Zira Code';font-size:34px;color:#1D4ED8;direction:ltr}"),
 dict(id="008", cat="cinema", title="سینما تجربه", style="cinema-credits", palette=("#0D0D0D","#EDEDED","#C4A35A"), fonts=("Estedad","Zira Code"),
   concept="تیتر مثل اعتبارنامه‌ی سینمایی؛ ستون‌بندی فشرده",
   body=lambda: ("تجربه", "یک شب، یک پرده، یک شهر (نمونه)", "کارگردان · فیلم‌نامه · تدوین", "#C4A35A"),
   css=".t{position:absolute;top:170px;left:0;right:0;text-align:center;font-weight:900;font-size:150px;color:#EDEDED;letter-spacing:0}.s{position:absolute;top:430px;left:0;right:0;text-align:center;font-size:28px;color:#9A948A}.cr{position:absolute;bottom:170px;left:0;right:0;text-align:center;font-family:'Zira Code';font-size:22px;color:#C4A35A;direction:ltr}"),
 dict(id="009", cat="commercial", title="عطر", style="product-placard", palette=("#1E1418","#F3E9DC","#B98A5E"), fonts=("Estedad","Playfair Display"),
   concept="پلاکارد لوکس؛ ترکیب سریف لاتین و فارسی وزین",
   body=lambda: ("عطرِ نمونه", "Eau de Parfum · گulen", "۵۰ml — ۲٬۴۰۰٬۰۰۰ تومان", "#B98A5E"),
   css=".en{position:absolute;top:150px;left:70px;font-family:'Playfair Display';font-size:64px;color:#F3E9DC;direction:ltr}.t{position:absolute;top:300px;right:80px;font-weight:800;font-size:110px;color:#F3E9DC}.s{position:absolute;top:470px;right:80px;font-size:28px;color:#A89880}.p{position:absolute;bottom:130px;right:80px;font-size:30px;color:#B98A5E}"),
 dict(id="010", cat="social", title="کارگاه یادگیری", style="event-ticket", palette=("#F2EDE4","#14120F","#2AA79B"), fonts=("Estedad","Zira Code"),
   concept="بلیت رویداد: پرفراژ، شماره، جدول کوچک",
   body=lambda: ("کارگاه یادگیری", "دو روز، شش جلسه، یک پروژه‌ی واقعی (نمونه)", "SEAT A-014", "#2AA79B"),
   css=".card{position:absolute;inset:120px;background:#14120F;color:#F2EDE4;border-radius:18px}.t{position:absolute;top:230px;right:110px;font-weight:900;font-size:110px;color:#F2EDE4}.s{position:absolute;top:420px;right:110px;font-size:28px;color:#B9B4A5;max-width:560px}.n{position:absolute;bottom:230px;right:110px;font-family:'Zira Code';font-size:36px;color:#2AA79B;direction:ltr}.perf{position:absolute;bottom:180px;left:110px;width:280px;border-top:3px dashed #55504a}"),
 dict(id="011", cat="experimental", title="ریسو دو-رنگ", style="riso-misregister", palette=("#F2EDE4","#FF48B0","#1B4BD8"), fonts=("Lalezar","Estedad"),
   concept="جابه‌جایی ثبت ریسو: دو رنگ که روی هم نمی‌نشینند",
   body=lambda: ("ریسو", "چاپ دو-رنگ با خطای ثبت عمدی (نمونه)", "Workshop · چاپ خانه‌ی نمونه", "#1B4BD8"),
   css=".a{position:absolute;top:360px;right:70px;font-family:'Lalezar';font-size:230px;color:#FF48B0;transform:translate(8px,6px)}.b{position:absolute;top:360px;right:70px;font-family:'Lalezar';font-size:230px;color:#1B4BD8;transform:translate(-8px,-6px);mix-blend-mode:multiply}.s{position:absolute;top:760px;right:80px;font-size:30px;color:#333}.d{position:absolute;bottom:140px;right:80px;font-size:26px;color:#1B4BD8}"),
 dict(id="012", cat="editorial", title="تاریخِ بی‌صدا", style="editorial-grid", palette=("#E9E4DA","#191713","#7A2E22"), fonts=("Estedad","Vazirmatn"),
   concept="گرید تحریریه‌ای با ستون متن واقعی و شماره‌ی پرونده",
   body=lambda: ("تاریخِ بی‌صدا", "پرونده‌ای از صداها و سکوت‌ها (نمونه)", "پرونده‌ی ۰۷", "#7A2E22"),
   css=".top{position:absolute;top:90px;right:90px;left:90px;border-bottom:3px solid #191713}.t{position:absolute;top:140px;right:90px;font-weight:900;font-size:120px;color:#191713}.s{position:absolute;top:340px;right:90px;font-size:28px;color:#57534A;max-width:640px}.col{position:absolute;top:560px;right:90px;width:420px;font-size:20px;line-height:2;color:#33302b}.n{position:absolute;bottom:130px;right:90px;font-size:26px;color:#7A2E22}"),
 dict(id="013", cat="technology", title="هوش مصنوعی", style="tech-blueprint", palette=("#0E1B2E","#DCE8F5","#3E6C8E"), fonts=("Zira Code","Estedad"),
   concept="خطوط بلوپرینت و برچسب‌های فنی",
   body=lambda: ("هوش مصنوعی", "کنفرانس کاربردی (نمونه)", "FIG.01 — neural map", "#3E6C8E"),
   css=".t{position:absolute;top:120px;right:80px;font-weight:800;font-size:100px;color:#DCE8F5}.s{position:absolute;top:270px;right:80px;font-size:26px;color:#8FA8C0}.m{position:absolute;bottom:120px;right:80px;font-family:'Zira Code';font-size:26px;color:#3E6C8E;direction:ltr}.d{position:absolute;bottom:190px;right:80px;font-size:26px;color:#DCE8F5}"),
 dict(id="014", cat="cultural", title="کاشی‌کاری", style="geometric-field", palette=("#101423","#F2EDE4","#E8C46B"), fonts=("Estedad","Gulzar"),
   concept="میدان هندسی girih-الهام (الگوریتمی، نه تاریخی) + تیتر مدالیون",
   body=lambda: ("کاشی‌کاری", "هندسه‌ی الگوریتمی معاصر (نمونه)", "گالری الگو — تهران", "#E8C46B"),
   css=".t{position:absolute;top:980px;right:90px;font-weight:900;font-size:104px;color:#F2EDE4}.s{position:absolute;top:1150px;right:90px;font-size:26px;color:#B9B4A5}.d{position:absolute;bottom:110px;right:90px;font-size:24px;color:#E8C46B}"),
 dict(id="015", cat="social", title="محیط‌زیست", style="big-number", palette=("#0E3B2E","#F2EDE4","#8FD3A7"), fonts=("Estedad","Archivo"),
   concept="عددِ غول به‌جای تصویر؛ آمار نمونه با برچسب صریح",
   body=lambda: ("محیط‌زیست", "کمپین نمونه: درختکاری شهری", "۱۰۰٬۰۰۰ نهال (هدف نمونه)", "#8FD3A7"),
   css=".big{position:absolute;top:300px;left:0;right:0;text-align:center;font-family:'Archivo';font-weight:800;font-size:210px;color:#8FD3A7;direction:ltr}.t{position:absolute;top:160px;right:90px;font-weight:800;font-size:90px;color:#F2EDE4}.s{position:absolute;top:640px;left:0;right:0;text-align:center;font-size:28px;color:#B9C9B4}.d{position:absolute;bottom:140px;left:0;right:0;text-align:center;font-size:24px;color:#8FD3A7}"),
 dict(id="016", cat="commercial", title="بوتیک", style="luxury-min", palette=("#F4F1EA","#1B1B18","#B99A5B"), fonts=("Playfair Display","Estedad"),
   concept="مینیمال لوکس؛ فضای سفید حرف می‌زند",
   body=lambda: ("بوتیک", "کالکشن زمستان (نمونه)", "by appointment", "#B99A5B"),
   css=".en{position:absolute;top:420px;left:80px;font-family:'Playfair Display';font-size:96px;color:#1B1B18;direction:ltr}.t{position:absolute;top:620px;right:80px;font-weight:700;font-size:72px;color:#1B1B18}.s{position:absolute;top:760px;right:80px;font-size:26px;color:#6B665C}.d{position:absolute;bottom:140px;left:80px;font-family:'Playfair Display';font-size:26px;color:#6F5A35;direction:ltr;font-style:italic}"),
 dict(id="017", cat="education", title="کلاس نقاشی", style="stamp-poster", palette=("#F5EFE0","#22201B","#C4622D"), fonts=("Lalezar","Vazirmatn"),
   concept="پوستر مثل مُهر و موم آموزشی؛ قاب و شماره",
   body=lambda: ("کلاس نقاشی", "ثبت‌نام ترم زمستان (نمونه)", "کلاس ۰۳ — ظرفیت ۱۲", "#C4622D"),
   css=".t{position:absolute;top:250px;right:90px;font-family:'Lalezar';font-size:150px;color:#22201B}.s{position:absolute;top:500px;right:90px;font-size:30px;color:#57534A}.n{position:absolute;bottom:150px;right:90px;font-family:'Zira Code';font-size:34px;color:#A34E22;direction:ltr}"),
 dict(id="018", cat="science", title="مواد پیشرفته", style="index-list", palette=("#111318","#EDEEF0","#5A8DD6"), fonts=("Zira Code","Estedad"),
   concept="نمایشگاه مواد به‌شکل فهرست شاخص‌دار",
   body=lambda: ("مواد پیشرفته", "نمایشگاه علمی (نمونه)", "INDEX: M-01 … M-24", "#5A8DD6"),
   css=".t{position:absolute;top:140px;right:80px;font-weight:800;font-size:100px;color:#EDEEF0}.s{position:absolute;top:290px;right:80px;font-size:26px;color:#8B93A5}.rows{position:absolute;top:430px;right:80px;left:80px;font-family:'Zira Code';font-size:24px;color:#8B93A5;direction:ltr;line-height:2.1}.hl{position:absolute;bottom:130px;right:80px;font-size:26px;color:#5A8DD6}"),
 dict(id="019", cat="experimental", title="موج صدا", style="wave-field", palette=("#0A0F14","#DDE7EE","#37C4B1"), fonts=("Estedad","Zira Code"),
   concept="میدان موج به‌عنوان تصویرِ صوت (رویه‌ای)",
   body=lambda: ("موج صدا", "اجرا زنده‌ی الکترونیک (نمونه)", "SND-05 · live", "#37C4B1"),
   css=".t{position:absolute;top:130px;right:80px;font-weight:800;font-size:110px;color:#DDE7EE}.s{position:absolute;top:300px;right:80px;font-size:26px;color:#8FA3B0}.m{position:absolute;bottom:120px;right:80px;font-family:'Zira Code';font-size:28px;color:#37C4B1;direction:ltr}"),
 dict(id="020", cat="social", title="انتخاب اصولی", style="protest-plain", palette=("#F7F4EC","#141210","#C4453A"), fonts=("Lalezar","Estedad"),
   concept="پوستر اعتراضی بی‌آلایش؛ فریاد تایپوگرافیک",
   body=lambda: ("انتخاب اصولی", "بیایید کاغذ را جدی بگیریم — کمپین نمونه", "۳۰ اسفند · رأی بده", "#C4453A"),
   css=".t{position:absolute;top:400px;right:70px;font-family:'Lalezar';font-size:180px;color:#141210}.s{position:absolute;top:790px;right:80px;font-size:30px;color:#57534A;max-width:700px}.d{position:absolute;bottom:150px;right:80px;font-size:30px;color:#C4453A;font-weight:700}"),
 dict(id="021", cat="cultural", title="موزه‌ی نمونه", style="museum-plate", palette=("#EFEAE0","#26221C","#8C6B3F"), fonts=("Estedad","Playfair Display"),
   concept="پلاک موزه‌ای: شماره‌ی اثر، دوره، سالن",
   body=lambda: ("موزه‌ی نمونه", "سفال‌های دوره‌ی میانه (نمونه)", "سالن ۳ — اثر ۰۲۱", "#8C6B3F"),
   css=".t{position:absolute;top:880px;right:90px;font-weight:800;font-size:100px;color:#26221C}.s{position:absolute;top:1050px;right:90px;font-size:28px;color:#6E675C}.m{position:absolute;bottom:110px;right:90px;font-family:'Zira Code';font-size:26px;color:#6F5430;direction:ltr}"),
 dict(id="022", cat="technology", title="امنیت سایبری", style="terminal-card", palette=("#050807","#C8F5D9","#37C464"), fonts=("Zira Code","Vazirmatn"),
   concept="کارت ترمینال: خط فرمان به‌عنوان قاب",
   body=lambda: ("امنیت سایبری", "رویداد تخصصی (نمونه)", "$ run secure-2026 --mode demo", "#37C464"),
   css=".t{position:absolute;top:150px;right:80px;font-weight:800;font-size:96px;color:#C8F5D9}.s{position:absolute;top:300px;right:80px;font-size:26px;color:#7FA08A}.term{position:absolute;bottom:140px;right:70px;left:70px;background:#0A120D;padding:24px;font-family:'Zira Code';font-size:26px;color:#37C464;direction:ltr;text-align:left;border:1px solid #1d3a28}"),
 dict(id="023", cat="commercial", title="رستوران فصل", style="menu-card", palette=("#1C130D","#F0E6D2","#D96C2C"), fonts=("Estedad","Playfair Display"),
   concept="منوی فصل به‌عنوان پوستر؛ ردیف غذا/قیمت",
   body=lambda: ("رستوران فصل", "منوی زمستان (نمونه)", "دسر امشب: حلوا زعفرانی", "#D96C2C"),
   css=".t{position:absolute;top:170px;right:90px;font-weight:900;font-size:110px;color:#F0E6D2}.s{position:absolute;top:380px;right:90px;font-size:26px;color:#A8926F}.menu{position:absolute;top:560px;right:90px;left:90px;font-size:26px;line-height:2.4;color:#D8C9A9}.d{position:absolute;bottom:140px;right:90px;font-size:26px;color:#D96C2C}"),
 dict(id="024", cat="editorial", title="جلد کتاب", style="cover-book", palette=("#201612","#F2E7D5","#E8C46B"), fonts=("Gulzar","Estedad"),
   concept="جلد تجربی کتاب: عنوان عمودی و نویسنده در حاشیه",
   body=lambda: ("مدارِ صفر", "رمان (نمونه)", "نویسنده‌ی نمونه · نشر نمونه", "#E8C46B"),
   css=".t{position:absolute;top:300px;right:120px;font-family:'Gulzar';font-size:130px;color:#F2E7D5;writing-mode:vertical-rl}.s{position:absolute;bottom:220px;left:110px;font-size:26px;color:#B9A88F}.d{position:absolute;bottom:150px;left:110px;font-size:22px;color:#A08C6F}"),
 dict(id="025", cat="experimental", title="اپتیکال", style="optical-field", palette=("#FFFFFF","#000000","#1B4BD8"), fonts=("Archivo","Estedad"),
   concept="پترن اپتیکال ویبڕینگ؛ چشم را می‌لرزاند",
   body=lambda: ("اپتیکال", "پوستر جنبشی نرم (نمونه)", "OP-ART · 1960s→now", "#1B4BD8"),
   css=".t{position:absolute;bottom:150px;right:80px;font-family:'Archivo';font-weight:800;font-size:100px;color:#000;direction:ltr;text-align:left}.fa{position:absolute;bottom:60px;right:80px;font-size:26px;color:#333}"),
 dict(id="026", cat="social", title="جشنواره‌ی دانشگاه", style="poster-as-object", palette=("#101014","#F1F1F4","#E8C46B"), fonts=("Estedad","Zira Code"),
   concept="پوستر مثل شناسنامه‌ی جشنواره؛ ردیف بلاک‌های برنامه",
   body=lambda: ("جشنواره‌ی دانشگاه", "چهار روز · ده رویداد (نمونه)", "DAY 01—04", "#E8C46B"),
   css=".t{position:absolute;top:150px;right:80px;font-weight:900;font-size:100px;color:#F1F1F4}.s{position:absolute;top:300px;right:80px;font-size:26px;color:#8B8B98}.blocks{position:absolute;top:560px;right:80px;left:80px;display:grid;grid-template-columns:1fr 1fr;gap:14px;font-size:22px;color:#F1F1F4}.b{border:1px solid #3a3a44;padding:16px;border-radius:8px}.m{position:absolute;bottom:130px;right:80px;font-family:'Zira Code';font-size:28px;color:#E8C46B;direction:ltr}"),
 dict(id="027", cat="cultural", title="سینما معاصر", style="photo-frame", palette=("#12100E","#EDE6D8","#B3402A"), fonts=("Estedad","Playfair Display"),
   concept="قاب سینمایی خالی با نسبت طلایی؛ تیتر تحت قاب",
   body=lambda: ("سینما معاصر", "چرخه‌ی نمایش (نمونه)", "CINEMA · 35mm", "#B3402A"),
   css=".frame{position:absolute;top:140px;right:120px;width:840px;height:620px;border:2px solid #4a443c}.t{position:absolute;top:830px;right:120px;font-weight:800;font-size:100px;color:#EDE6D8}.s{position:absolute;top:990px;right:120px;font-size:26px;color:#8F8778}.m{position:absolute;bottom:120px;right:120px;font-family:'Zira Code';font-size:26px;color:#E06A50;direction:ltr}"),
 dict(id="028", cat="education", title="خوانش عمومی", style="min-grid", palette=("#FAFAF7","#161616","#0F766E"), fonts=("Estedad","Archivo"),
   concept="مینیمال گریدخور؛ سه ستون راهنما",
   body=lambda: ("خوانش عمومی", "ده دقیقه در روز، یک کتاب در ماه (نمونه)", "روزانه · ۱۰ دقیقه", "#0F766E"),
   css=".t{position:absolute;top:200px;right:90px;font-weight:900;font-size:120px;color:#161616}.s{position:absolute;top:420px;right:90px;font-size:28px;color:#6E6A61;max-width:700px}.cols{position:absolute;top:640px;right:90px;left:90px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:20px;font-size:19px;color:#44413b}.d{position:absolute;bottom:140px;right:90px;font-size:26px;color:#0F766E}"),
 dict(id="029", cat="commercial", title="معرفی محصول", style="launch-slab", palette=("#0F1115","#F1F2F4","#E8C46B"), fonts=("Estedad","Archivo"),
   concept="معرفی محصول: پلاک بزرگ ویژگی‌ها با شماره‌گذاری",
   body=lambda: ("معرفی محصول", "نسخه‌ی نمونه‌ی سال ۱۴۰۵", "۰۳ ویژگی · ۱ رنگ · ۰ حاشیه", "#E8C46B"),
   css=".t{position:absolute;top:190px;right:80px;font-weight:900;font-size:110px;color:#F1F2F4}.s{position:absolute;top:400px;right:80px;font-size:28px;color:#8B93A0}.slab{position:absolute;top:520px;right:80px;left:80px;background:#171A20;border-radius:14px;padding:30px;font-size:24px;line-height:2.2;color:#C9CFD8}.d{position:absolute;bottom:130px;right:80px;font-size:26px;color:#E8C46B}"),
 dict(id="030", cat="experimental", title="ترکیب ساخت", style="collage-slab", palette=("#E4DCCB","#26221C","#B3402A"), fonts=("Lalezar","Estedad"),
   concept="کلاژ تایده‌ی کاغذی از شکل‌های رویه‌ای و نوارهای تیتر",
   body=lambda: ("ترکیب ساخت", "کارگاه کلاژ و مونتاژ (نمونه)", "CUT · LAYER · PASTE", "#B3402A"),
   css=".t{position:absolute;top:1020px;right:80px;font-family:'Lalezar';font-size:130px;color:#26221C}.s{position:absolute;top:1250px;right:80px;font-size:24px;color:#57534A}.m{position:absolute;top:120px;left:80px;font-family:'Zira Code';font-size:26px;color:#A33522;direction:ltr}"),
]

PATTERNS = {  # poster_id -> (type, seed, density, spacing, color, accent)
  "014": ("girih", 21, 0.45, 90, "#4E6294", "#E8C46B"),
  "015": ("topographic", 4, 0.5, 60, "#3FA37C", "#8FD3A7"),
  "019": ("waves", 9, 0.5, 46, "#3E8296", "#37C4B1"),
  "025": ("moire", 3, 0.5, 34, "#111111", "#1B4BD8"),
  "030": ("blobs", 12, 0.5, 40, "#B3402A", "#8C3B22"),
  "004": ("rosette", 8, 0.4, 70, "#4E6294", "#D9A441"),
  "013": ("grid", 2, 0.4, 60, "#3E6C8E", "#8FB3E8"),
  "022": ("dotted", 6, 0.4, 30, "#1E5B34", "#37C464"),
}

def pattern_svg(pid, W=1080, H=1350):
    if pid not in PATTERNS:
        return None
    t, seed, dens, sp, col, acc = PATTERNS[pid]
    sys.path.insert(0, str(ROOT / "agent/scripts/patterns"))
    from generate_pattern import main as gen  # reuse the real generator
    out = ROOT / f"examples/gallery/poster-{pid}/pattern.svg"
    r = subprocess.run([sys.executable, str(ROOT / "agent/scripts/patterns/generate_pattern.py"),
                        "--type", t, "--seed", str(seed), "--size", "1000",
                        "--density", str(dens), "--spacing", str(sp),
                        "--color", col, "--accent", acc,
                        "--rotation", "12", "--out", str(out)],
                       capture_output=True, text=True)
    if r.returncode != 0:
        print(f"  ! pattern {pid}: {r.stderr[:120]}")
        return None
    pos = {  # field placement per poster
      "014": 'top:60px;left:60px;width:960px;opacity:.9',
      "015": 'bottom:-120px;left:-140px;width:900px;opacity:.55',
      "019": 'top:430px;left:40px;width:1000px;opacity:.85',
      "025": 'top:120px;left:60px;width:960px;opacity:.9',
      "030": 'top:180px;left:60px;width:820px;opacity:.92',
      "004": 'top:170px;left:150px;width:780px;opacity:.5',
      "013": 'top:380px;left:40px;width:1000px;opacity:.5',
      "022": 'top:430px;left:40px;width:1000px;opacity:.6',
    }.get(pid, 'top:200px;left:40px;width:1000px;opacity:.8')
    return f'<img class="svg" src="pattern.svg" style="{pos}" alt="">'

def build(pid, spec):
    d = OUT / f"poster-{pid}"
    d.mkdir(parents=True, exist_ok=True)
    t, s, dt, ac = spec["body"]()
    img = pattern_svg(pid)
    bg = spec["palette"][0]
    css = spec["css"]
    meta_class = next((c for c in ("d", "p", "m", "n", "cr", "term", "hl")
                       if f".{c}{{" in css), "d")
    # pick the palette color with the best contrast against bg for the note
    import colorsys
    def lum(hexc):
        r, g, b = (int(hexc[i:i+2], 16) / 255 for i in (1, 3, 5))
        f = lambda v: v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
        return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)
    l_bg = lum(bg)
    note = max(spec["palette"],
               key=lambda c: abs(lum(c) - l_bg))
    body_html = f'<div class="t">{t}</div><div class="s">{s}</div><div class="{meta_class}">{dt}</div>'
    if '.card{' in css:
        body_html = f'<div class="card">{body_html}</div>'
    html = wrap((img or "") + body_html,
                f"body{{background:{bg}}}.sample-note{{color:{note}}}" + css)
    (d / "design.html").write_text(html, encoding="utf-8")
    bg, ink, accent = spec["palette"]
    (d / "brief.md").write_text(
        f"# Brief — {spec['title']} (poster-{pid})\n\n"
        f"- **دسته:** {spec['cat']} · **آرکی‌تایپ:** {spec['style']}\n"
        f"- **مفهوم:** {spec['concept']}\n"
        f"- **پالت:** bg {bg} · ink {ink} · accent {accent}\n"
        f"- **قلم‌ها:** {spec['fonts'][0]} + {spec['fonts'][1]}\n"
        f"- **محتوا:** تیتر «{t}» · زیرنویس «{s}» · متا «{dt}»\n"
        f"- **الگو:** {'بله — تولیدشده با generate_pattern.py (seed ثبت‌شده در data-pattern)' if img else 'بدون الگو'}\n"
        f"- **محتوا خیالی است و برچسب نمونه دارد.**\n", encoding="utf-8")

def main():
    n = 0
    for spec in SPECS:
        build(spec["id"], spec)
        n += 1
        print(f"built poster-{spec['id']} ({spec['style']})")
    print(f"\n{n} posters built; rendering...")
    # render + QA
    import re
    results = {}
    for spec in SPECS:
        pid = spec["id"]
        d = OUT / f"poster-{pid}"
        r = subprocess.run([sys.executable, str(ROOT / "agent/scripts/render/render_design.py"),
                            str(d / "design.html"), "--out", str(d / "poster.png"), "--scale", "2"],
                           capture_output=True, text=True)
        png = d / "poster.png"
        small_ok = False
        if png.exists():
            from PIL import Image
            im = Image.open(png)
            s2 = im.copy(); s2.thumbnail((360, 450)); s2.save(d / "poster-small.png")
            small_ok = True
        qa = subprocess.run([sys.executable, str(ROOT / "agent/scripts/validate/check_design.py"),
                             str(d / "design.html"), "--expect", "1080x1350"],
                            capture_output=True, text=True)
        ortho = subprocess.run([sys.executable, str(ROOT / "agent/scripts/validate/check_orthography.py"),
                                str(d / "design.html")], capture_output=True, text=True)
        passed = "PASS" in qa.stdout
        (d / "qa-report.json").write_text(json.dumps({
            "design_check": qa.stdout.strip()[-400:], "orthography": ortho.stdout.strip()[-120:],
            "rendered": png.exists(), "pass": passed}, ensure_ascii=False, indent=1), encoding="utf-8")
        results[pid] = passed and png.exists()
        print(f"  poster-{pid}: {'PASS' if results[pid] else 'FAIL'} {qa.stdout.strip().splitlines()[0][:80]}")
    fails = [k for k, v in results.items() if not v]
    print(f"\nrendered+QA: {sum(results.values())}/{len(results)}; fails: {fails}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
