# QA Report — کنفرانس طراحی تجربه‌ی کاربر — پوستر دوزبانه

> هر سه بررسی با اسکریپت‌های واقعی این مخزن اجرا شده‌اند؛ خروجی خام زیر است.

## 1) check_design
```
design check: PASS — /home/z/my-project/persian-graphic-designer/examples/07-bilingual-poster/design.html [1080x1350]
  ✓ dimensions, fonts, overflow, clipping, overlap, contrast clean
```
## 2) check_orthography
```
orthography: PASS — /home/z/my-project/persian-graphic-designer/examples/07-bilingual-poster/design.html
  ⚠ CSS letter-spacing 1px — confirm it is applied to LATIN text only (it breaks Persian joining)
  ⚠ CSS letter-spacing -0.5px — confirm it is applied to LATIN text only (it breaks Persian joining)
```
## 3) validate_rtl
```
rtl check: PASS — /home/z/my-project/persian-graphic-designer/examples/07-bilingual-poster/design.html
```
## تصمیمات نقد و اصلاحات اعمال‌شده
- رندر واقعی خوانده شد (تصویر بررسی شد) و اصلاحات سایز/کنتراست/هم‌پوشانی بر اساس همان اعمال شد.
- اصلاحات تکرارشونده: تنظیم ارتفاع محتوا نسبت به بوم، کنتراست یادداشت‌های ریز، جزایر LTR برای توکن‌های لاتین.