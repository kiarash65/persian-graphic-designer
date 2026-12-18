# QA Report — هندسه‌ی شب (نمونه ۱۱)

خروجی خام ابزارها:

```
design check: PASS — examples/agent-generated/11-pattern-poster/design.html [1080x1350]
  ✓ dimensions, fonts, overflow, clipping, overlap, contrast clean
orthography: PASS — Persian characters, punctuation and ZWNJ patterns clean
rtl check: PASS
render_design: fonts loaded: Estedad, Vazirmatn
```

## اصلاحات اعمال‌شده در حلقه

- بازچینش پایین: facts به ردیف افقی سه‌تایی + sub تک‌خطی (روی‌هم‌افتادگی ۰٫۶۳ بین sub و facts)
- کنتراست پانوشت: #6E6A5E → #8A8578
- کشف باگ واقعی: بازتولید fonts.css بعد از جابه‌جایی مخزن مسیرهای قدیمی را برگردانده بود —
  رفع در `agent/scripts/fonts/gen_fonts_css.py` (حالا `../../../resources/fonts/open/`)

## بازبینی بصری

شمسه‌ی طلایی خوانا و مرکزیت دارد؛ هافتون فقط حاشیه است؛ تیتر در یک‌نگاه.
در ۳۳٪ زوم تیتر و تاریخ خوانا هستند.
