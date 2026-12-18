# QA Report — ۵ اشتباه رایج در طراحی پوستر فارسی — کاروسل ۵ اسلایدی

> هر سه بررسی با اسکریپت‌های واقعی این مخزن اجرا شده‌اند؛ خروجی خام زیر است.

## 1) check_design
```
design check: PASS — /home/z/my-project/persian-graphic-designer/examples/10-carousel/slide-01.html [1080x1350]
  ✓ dimensions, fonts, overflow, clipping, overlap, contrast clean
```
## 2) check_orthography
```
orthography: PASS — /home/z/my-project/persian-graphic-designer/examples/10-carousel/slide-01.html
  ✓ Persian characters, punctuation and ZWNJ patterns clean
```
## 3) validate_rtl
```
rtl check: PASS — /home/z/my-project/persian-graphic-designer/examples/10-carousel/slide-01.html
```
## اسلایدهای دیگر (کاروسل)
```
design check: PASS — /home/z/my-project/persian-graphic-designer/examples/10-carousel/slide-02.html [1080x1350]
rtl check: PASS — /home/z/my-project/persian-graphic-designer/examples/10-carousel/slide-02.html
orthography: PASS — /home/z/my-project/persian-graphic-designer/examples/10-carousel/slide-02.html
design check: PASS — /home/z/my-project/persian-graphic-designer/examples/10-carousel/slide-03.html [1080x1350]
rtl check: PASS — /home/z/my-project/persian-graphic-designer/examples/10-carousel/slide-03.html
orthography: PASS — /home/z/my-project/persian-graphic-designer/examples/10-carousel/slide-03.html
design check: PASS — /home/z/my-project/persian-graphic-designer/examples/10-carousel/slide-04.html [1080x1350]
rtl check: PASS — /home/z/my-project/persian-graphic-designer/examples/10-carousel/slide-04.html
orthography: PASS — /home/z/my-project/persian-graphic-designer/examples/10-carousel/slide-04.html
design check: PASS — /home/z/my-project/persian-graphic-designer/examples/10-carousel/slide-05.html [1080x1350]
rtl check: PASS — /home/z/my-project/persian-graphic-designer/examples/10-carousel/slide-05.html
orthography: PASS — /home/z/my-project/persian-graphic-designer/examples/10-carousel/slide-05.html
```
## تصمیمات نقد و اصلاحات اعمال‌شده
- رندر واقعی خوانده شد (تصویر بررسی شد) و اصلاحات سایز/کنتراست/هم‌پوشانی بر اساس همان اعمال شد.
- اصلاحات تکرارشونده: تنظیم ارتفاع محتوا نسبت به بوم، کنتراست یادداشت‌های ریز، جزایر LTR برای توکن‌های لاتین.