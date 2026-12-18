# QA Report — واگن آخر (نمونه ۱۲، AntiAlgorithm)

## ۱) check_svg روی طراحی تمیز (سنجش کنتراست/سرریز/اندازه)

```
texts checked: 11
no text problems found. Now look at both renders yourself.
exit: 0
```

## ۲) check_svg روی نسخه‌ی roughened (نگاه روش؛ مبنای screenshot.png)

```
texts checked: 11
no text problems found. Now look at both renders yourself.
exit: 0
```

## ۳) check_orthography

```
orthography: PASS — Persian characters, punctuation and ZWNJ patterns clean
```

## ۴) حرکت ثبت‌شده

```
2026-12-18  poster: one-stencil silkscreen, type-only, metro-car rhythm in black + dusk orange
```

## اصلاحات واقعی در طول حلقه (یافته‌های ابزار + چشم)

- RTL در SVG: `text-anchor="end"` برای متن RTL سرریز راست می‌داد (rect تا ۱۳۳۱px)
  → `start`. مستند شد در docs/RTL_GUIDE.md.
- ستون متن روی میله‌ی چهارم افتاده بود (کنتراست ۱٫۰۰ واقعی) → بازچینش طبق
  تقسیم یک‌سوم/دوسوم بذر.
- کنتراست واقعی پانوشت ۳٫۴۶ → #948E80.
- ارتقای نمونه‌گیر کنتراست check_svg (فاصله‌ی پاک‌سازی + نمونه‌های افقی) —
  false-positiveهای ۱٫۰۰ روی ستون متراکم از بین رفت.

## نقد بصری نهایی

- قوی: مُهر روش سیلیک‌اسکرین با لبه‌های دست‌ساز، ریتم عمودی واگن، تیتر دو-زبانه،
  بدون شیء قهرمان — دقیقاً طبق بذر.
- نکته‌ی جزئی (عمدی): قاب خالی بالا void سیلیک‌اسکرین است؛ در چاپ واقعی با
  جوهر نیم‌پوشش richer می‌شود.
