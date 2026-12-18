# QA Report — نستعلیق؛ خطِ آهنگین — پوستر ادیتوریال لوکس

> هر سه بررسی با اسکریپت‌های واقعی این مخزن اجرا شده‌اند؛ خروجی خام زیر است.

## 1) check_design
```
design check: PASS — /home/z/my-project/persian-graphic-designer/examples/09-luxury-calligraphy/design.html [1080x1350]
  ✓ dimensions, fonts, overflow, clipping, overlap, contrast clean
```
## 2) check_orthography
```
orthography: PASS — /home/z/my-project/persian-graphic-designer/examples/09-luxury-calligraphy/design.html
  ⚠ CSS letter-spacing 2px — confirm it is applied to LATIN text only (it breaks Persian joining)
```
## 3) validate_rtl
```
rtl check: PASS — /home/z/my-project/persian-graphic-designer/examples/09-luxury-calligraphy/design.html
```
## تصمیمات نقد و اصلاحات اعمال‌شده
- رندر واقعی خوانده شد (تصویر بررسی شد) و اصلاحات سایز/کنتراست/هم‌پوشانی بر اساس همان اعمال شد.
- اصلاحات تکرارشونده: تنظیم ارتفاع محتوا نسبت به بوم، کنتراست یادداشت‌های ریز، جزایر LTR برای توکن‌های لاتین.