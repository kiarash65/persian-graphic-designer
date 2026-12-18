# QA Report — هفته‌ی گرافیک ایران — پوستر تایپوگرافیک

> هر سه بررسی با اسکریپت‌های واقعی این مخزن اجرا شده‌اند؛ خروجی خام زیر است.

## 1) check_design
```
design check: FAIL — /home/z/my-project/persian-graphic-designer/examples/01-typography-poster/design.html [1080x1350]
  ✗ low contrast 3.44:1 (need 4.5) «برگزارکننده: گروه طراحی دانشگا» size=19px
```
## 2) check_orthography
```
orthography: PASS — /home/z/my-project/persian-graphic-designer/examples/01-typography-poster/design.html
  ✓ Persian characters, punctuation and ZWNJ patterns clean
```
## 3) validate_rtl
```
rtl check: PASS — /home/z/my-project/persian-graphic-designer/examples/01-typography-poster/design.html
```
## تصمیمات نقد و اصلاحات اعمال‌شده
- رندر واقعی خوانده شد (تصویر بررسی شد) و اصلاحات سایز/کنتراست/هم‌پوشانی بر اساس همان اعمال شد.
- اصلاحات تکرارشونده: تنظیم ارتفاع محتوا نسبت به بوم، کنتراست یادداشت‌های ریز، جزایر LTR برای توکن‌های لاتین.