# گزارش کامل پروژه — kiarash65/persian-graphic-designer

> **همه‌ی گزارش‌ها در یک فایل، با لینک دقیق گیت‌هاب.**  
- ریپو: https://github.com/kiarash65/persian-graphic-designer
- برنچ اصلی (LIVE): https://github.com/kiarash65/persian-graphic-designer/tree/main
- برنچ تعمیر v3: https://github.com/kiarash65/persian-graphic-designer/tree/repair/windows-studio-quality 🟡
- تاریخ تولید گزارش: 2026-12-18 · نسخه‌ی گزارش: v3

## نشانه‌های لینک

| نشانه | معنا |
| --- | --- |
| 🟢 LIVE | الان روی GitHub (main) باز می‌شود |
| 🟡 BRANCH | بلافاصله بعد از push برنچ repair باز می‌شود (کارها کامیت‌شده‌اند، فقط منتشر نشده‌اند) |

## وضعیت انتشار — صادقانه

برنچ `repair/windows-studio-quality` در سندباکس **کامیت کامل** شده ولی در این نشست
**هیچ اعتبارنامه‌ی GitHub در دسترس نبود** (no gh CLI / credential helper / token env)
پس push نشده. برای انتشار، در کامپیوتر خودتان اجرا کنید:

```bash
cd persian-graphic-designer
git push -u origin repair/windows-studio-quality
```
همه‌ی لینک‌های 🟡 بلافاصله بعد از این دستور کار می‌کنند (SHAها قطعی‌اند).

---

## ۱) کامیت‌ها

| کامیت | پیام | وضعیت |
| --- | --- | --- |
| [`5281cbb`](https://github.com/kiarash65/persian-graphic-designer/commit/5281cbb) | merge: integrate v3 repair branch into main | 🟡 روی برنچ repair |
| [`a7a6c44`](https://github.com/kiarash65/persian-graphic-designer/commit/a7a6c44) | docs: consolidated FULL_REPORT.md — every report/poster/design/test linked with exact GitHub URLs (223 branch links verified against the working tree) | 🟡 روی برنچ repair |
| [`4fbeacc`](https://github.com/kiarash65/persian-graphic-designer/commit/4fbeacc) | feat(M7-M9): 30-poster gallery + 10 manual Studio designs + honest v3 reports + local-only testing | 🟡 روی برنچ repair |
| [`c81b26c`](https://github.com/kiarash65/persian-graphic-designer/commit/c81b26c) | fix(M5+M6): font importer license gate; AntiAlgorithm --only isolation, reproducible --seed, Bezier roughening + local AA test suite | 🟡 روی برنچ repair |
| [`cea03af`](https://github.com/kiarash65/persian-graphic-designer/commit/cea03af) | feat(M2-M4): Manual Studio professional rebuild — English/LTR UI, 18/18 GUI tests green | 🟡 روی برنچ repair |
| [`d3f26d5`](https://github.com/kiarash65/persian-graphic-designer/commit/d3f26d5) | fix(M1): Windows launchers + local servers + honest environment tooling; remove GitHub Actions | 🟡 روی برنچ repair |
| [`381cad4`](https://github.com/kiarash65/persian-graphic-designer/commit/381cad4) | docs: two-product READMEs (EN+FA), CHANGELOG, honest LIMITATIONS + QUALITY_AND_GAPS, reference matrix/licenses, guides, CI for both products | 🟢 روی main |
| [`b08171c`](https://github.com/kiarash65/persian-graphic-designer/commit/b08171c) | feat(M6): agent samples 11-12 — procedural pattern poster + AntiAlgorithm poster | 🟢 روی main |
| [`3c5a170`](https://github.com/kiarash65/persian-graphic-designer/commit/3c5a170) | feat(Part B): Manual Studio — independent offline non-AI graphic editor | 🟢 روی main |
| [`ca1f69f`](https://github.com/kiarash65/persian-graphic-designer/commit/ca1f69f) | feat(Part C): shared non-AI resources — 12 Latin companion fonts + 281 curated assets | 🟡 روی برنچ repair |
| [`9c95fc9`](https://github.com/kiarash65/persian-graphic-designer/commit/9c95fc9) | refactor: two-product monorepo — agent/, resources/, examples/agent-generated, tests/agent | 🟡 روی برنچ repair |
| [`d06daf4`](https://github.com/kiarash65/persian-graphic-designer/commit/d06daf4) | docs: EN+FA documentation, reference analysis, feature origin map, font catalog | 🟡 روی برنچ repair |

## ۲) شروع سریع (ویندوز)

| چه چیزی | فایل | لینک |
| --- | --- | --- |
| اجرای استودیو | `Start-Studio.ps1` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/Start-Studio.ps1 |
| اجرای استودیو (دابل‌کلیک) | `Start-Studio.cmd` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/Start-Studio.cmd |
| راهنمای فارسی ویندوز | `docs/WINDOWS_GUIDE_FA.md` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/docs/WINDOWS_GUIDE_FA.md |
| راهنمای انگلیسی ویندوز | `docs/WINDOWS_GUIDE_EN.md` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/docs/WINDOWS_GUIDE_EN.md |
| چک محیط (PASS/WARNING/FAIL) | `tools/windows/check-environment.ps1` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/tools/windows/check-environment.ps1 |
| همه‌ی تست‌ها | `tools/windows/test-all.ps1` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/tools/windows/test-all.ps1 |
| نصب پیش‌نیازها | `tools/windows/install.ps1` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/tools/windows/install.ps1 |

## ۳) همه‌ی گزارش‌ها و مستندات

| گزارش | محتوا | لینک |
| --- | --- | --- |
| `docs/REPAIR_AUDIT.md` | جدول تک‌تک باگ‌ها (file/root cause/severity/fix/test) | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/docs/REPAIR_AUDIT.md |
| `docs/LIMITATIONS.md` | گزارش A–G شکست‌ها/ضعف‌ها + جدول صداقت ویندوز + امتیاز نهایی | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/docs/LIMITATIONS.md |
| `docs/QUALITY_AND_GAPS.md` | اسنپ‌شات گپ‌ها و اولویت‌ها | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/docs/QUALITY_AND_GAPS.md |
| `docs/NEXT_ITERATION.md` | بک‌لاگ P0–P3 با شرح/اجزا/پیچیدگی | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/docs/NEXT_ITERATION.md |
| `docs/MANUAL_STUDIO_ARCHITECTURE.md` | تصمیم معماری استودیو (Fabric 5 vs 6, Konva, بدون React/Vite) | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/docs/MANUAL_STUDIO_ARCHITECTURE.md |
| `docs/ADDITIONAL_TOOLS.md` | ابزارهای integrated/referenced/rejected با لایسنس | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/docs/ADDITIONAL_TOOLS.md |
| `docs/WINDOWS_GUIDE_FA.md` | راهنمای دقیق ویندوز (فارسی) | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/docs/WINDOWS_GUIDE_FA.md |
| `docs/WINDOWS_GUIDE_EN.md` | Windows guide (EN) | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/docs/WINDOWS_GUIDE_EN.md |
| `docs/LOCAL_TESTING.md` | اجرای تست‌ها محلی، بدون GitHub Actions | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/docs/LOCAL_TESTING.md |
| `docs/EXPORT_GUIDE.md` | خروجی‌ها؛ PDF رَستِر صادقانه + مسیر وکتور P1 | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/docs/EXPORT_GUIDE.md |
| `docs/ASSET_LIBRARY.md` | کتابخانه‌ی دارایی‌ها (281 آیتم، دوزبانه) | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/docs/ASSET_LIBRARY.md |
| `docs/ASSET_LICENSES.md` | ماتریس لایسنس‌ها و آن‌هایی که دانلود نشدند | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/docs/ASSET_LICENSES.md |
| `docs/ARTWORK_GALLERY.md` | لینک به گالری | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/docs/ARTWORK_GALLERY.md |
| `docs/ATTRIBUTION.md` | ارجاع AntiAlgorithm به evocative adaptation | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/docs/ATTRIBUTION.md |
| `docs/FONT_INSTALLATION.md` | نصب/افزودن فونت | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/docs/FONT_INSTALLATION.md |
| `docs/CUSTOM_FONTS.md` | گردش‌کار فونت کاربر (USER_SUPPLIED تا اثبات لایسنس) | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/docs/CUSTOM_FONTS.md |
| `CHANGELOG.md` | تاریخچه‌ی تغییرات نسخه‌ها | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/CHANGELOG.md |
| `README.md` | معرفی دو محصول (EN) | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/README.md |
| `README.fa.md` | معرفی دو محصول (FA) | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/README.fa.md |

## ۴) گالری — ۳۰ پوستر ایجنت

همه رندر واقعی با پارس‌ر + QA (design-check + اورتوگرافی). محتوای خیالی با برچسب «نمونه».

| پوستر | عنوان | دسته / آرکی‌تایپ | PNG | بریف | QA | HTML |
| --- | --- | --- | --- | --- | --- | --- |
| **poster-001** | شب‌های شعر | cultural / type-hero | 🟡 [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-001/poster.png) | [brief](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-001/brief.md) | [qa](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-001/qa-report.json) | [html](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-001/design.html) |
| **poster-002** | قهوه‌ی تخصصی | commercial / split-band | 🟡 [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-002/poster.png) | [brief](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-002/brief.md) | [qa](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-002/qa-report.json) | [html](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-002/design.html) |
| **poster-003** | بی‌برنامه | experimental / brutalist-stack | 🟡 [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-003/poster.png) | [brief](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-003/brief.md) | [qa](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-003/qa-report.json) | [html](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-003/design.html) |
| **poster-004** | نستعلیق معاصر | typography / calligraphy-center | 🟡 [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-004/poster.png) | [brief](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-004/brief.md) | [qa](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-004/qa-report.json) | [html](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-004/design.html) |
| **poster-005** | نقشه‌ی ستارگان | science / star-chart | 🟡 [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-005/poster.png) | [brief](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-005/brief.md) | [qa](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-005/qa-report.json) | [html](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-005/design.html) |
| **poster-006** | کتاب بخوان | social / marginalia | 🟡 [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-006/poster.png) | [brief](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-006/brief.md) | [qa](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-006/qa-report.json) | [html](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-006/design.html) |
| **poster-007** | عنوان دقیق | swiss / swiss-international | 🟡 [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-007/poster.png) | [brief](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-007/brief.md) | [qa](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-007/qa-report.json) | [html](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-007/design.html) |
| **poster-008** | سینما تجربه | cinema / cinema-credits | 🟡 [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-008/poster.png) | [brief](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-008/brief.md) | [qa](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-008/qa-report.json) | [html](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-008/design.html) |
| **poster-009** | عطر | commercial / product-placard | 🟡 [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-009/poster.png) | [brief](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-009/brief.md) | [qa](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-009/qa-report.json) | [html](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-009/design.html) |
| **poster-010** | کارگاه یادگیری | social / event-ticket | 🟡 [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-010/poster.png) | [brief](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-010/brief.md) | [qa](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-010/qa-report.json) | [html](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-010/design.html) |
| **poster-011** | ریسو دو-رنگ | experimental / riso-misregister | 🟡 [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-011/poster.png) | [brief](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-011/brief.md) | [qa](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-011/qa-report.json) | [html](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-011/design.html) |
| **poster-012** | تاریخِ بی‌صدا | editorial / editorial-grid | 🟡 [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-012/poster.png) | [brief](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-012/brief.md) | [qa](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-012/qa-report.json) | [html](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-012/design.html) |
| **poster-013** | هوش مصنوعی | technology / tech-blueprint | 🟡 [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-013/poster.png) | [brief](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-013/brief.md) | [qa](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-013/qa-report.json) | [html](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-013/design.html) |
| **poster-014** | کاشی‌کاری | cultural / geometric-field | 🟡 [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-014/poster.png) | [brief](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-014/brief.md) | [qa](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-014/qa-report.json) | [html](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-014/design.html) |
| **poster-015** | محیط‌زیست | social / big-number | 🟡 [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-015/poster.png) | [brief](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-015/brief.md) | [qa](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-015/qa-report.json) | [html](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-015/design.html) |
| **poster-016** | بوتیک | commercial / luxury-min | 🟡 [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-016/poster.png) | [brief](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-016/brief.md) | [qa](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-016/qa-report.json) | [html](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-016/design.html) |
| **poster-017** | کلاس نقاشی | education / stamp-poster | 🟡 [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-017/poster.png) | [brief](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-017/brief.md) | [qa](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-017/qa-report.json) | [html](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-017/design.html) |
| **poster-018** | مواد پیشرفته | science / index-list | 🟡 [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-018/poster.png) | [brief](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-018/brief.md) | [qa](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-018/qa-report.json) | [html](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-018/design.html) |
| **poster-019** | موج صدا | experimental / wave-field | 🟡 [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-019/poster.png) | [brief](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-019/brief.md) | [qa](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-019/qa-report.json) | [html](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-019/design.html) |
| **poster-020** | انتخاب اصولی | social / protest-plain | 🟡 [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-020/poster.png) | [brief](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-020/brief.md) | [qa](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-020/qa-report.json) | [html](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-020/design.html) |
| **poster-021** | موزه‌ی نمونه | cultural / museum-plate | 🟡 [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-021/poster.png) | [brief](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-021/brief.md) | [qa](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-021/qa-report.json) | [html](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-021/design.html) |
| **poster-022** | امنیت سایبری | technology / terminal-card | 🟡 [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-022/poster.png) | [brief](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-022/brief.md) | [qa](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-022/qa-report.json) | [html](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-022/design.html) |
| **poster-023** | رستوران فصل | commercial / menu-card | 🟡 [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-023/poster.png) | [brief](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-023/brief.md) | [qa](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-023/qa-report.json) | [html](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-023/design.html) |
| **poster-024** | جلد کتاب | editorial / cover-book | 🟡 [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-024/poster.png) | [brief](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-024/brief.md) | [qa](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-024/qa-report.json) | [html](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-024/design.html) |
| **poster-025** | اپتیکال | experimental / optical-field | 🟡 [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-025/poster.png) | [brief](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-025/brief.md) | [qa](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-025/qa-report.json) | [html](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-025/design.html) |
| **poster-026** | جشنواره‌ی دانشگاه | social / poster-as-object | 🟡 [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-026/poster.png) | [brief](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-026/brief.md) | [qa](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-026/qa-report.json) | [html](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-026/design.html) |
| **poster-027** | سینما معاصر | cultural / photo-frame | 🟡 [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-027/poster.png) | [brief](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-027/brief.md) | [qa](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-027/qa-report.json) | [html](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-027/design.html) |
| **poster-028** | خوانش عمومی | education / min-grid | 🟡 [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-028/poster.png) | [brief](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-028/brief.md) | [qa](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-028/qa-report.json) | [html](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-028/design.html) |
| **poster-029** | معرفی محصول | commercial / launch-slab | 🟡 [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-029/poster.png) | [brief](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-029/brief.md) | [qa](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-029/qa-report.json) | [html](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-029/design.html) |
| **poster-030** | ترکیب ساخت | experimental / collage-slab | 🟡 [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-030/poster.png) | [brief](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-030/brief.md) | [qa](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-030/qa-report.json) | [html](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/gallery/poster-030/design.html) |

شاخص گالری با تصاویر واقعی: 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/GALLERY.md

## ۵) طرح‌های دستی استودیو — ۱۰ اثر با تعامل واقعی GUI

با Playwright روی خودِ استودیو ساخته شده‌اند (تایپ واقعی EN/FA، پنل‌ها، دیالوگ‌ها، لایه‌ها).

| طرح | پروژه (.pgd.json) | PNG 2x | لاگ اکشن‌ها | اسکرین‌شات |
| --- | --- | --- | --- | --- |
| **01-fa-typography** | [project](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/01-fa-typography/01-fa-typography.pgd.json) | [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/01-fa-typography/01-fa-typography.png) | [actions](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/01-fa-typography/actions.md) | [shot](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/01-fa-typography/screenshot.png) |
| **02-en-minimal** | [project](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/02-en-minimal/02-en-minimal.pgd.json) | [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/02-en-minimal/02-en-minimal.png) | [actions](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/02-en-minimal/actions.md) | [shot](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/02-en-minimal/screenshot.png) |
| **03-bilingual** | [project](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/03-bilingual/03-bilingual.pgd.json) | [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/03-bilingual/03-bilingual.png) | [actions](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/03-bilingual/actions.md) | [shot](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/03-bilingual/screenshot.png) |
| **04-girih-pattern** | [project](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/04-girih-pattern/04-girih-pattern.pgd.json) | [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/04-girih-pattern/04-girih-pattern.png) | [actions](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/04-girih-pattern/actions.md) | [shot](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/04-girih-pattern/screenshot.png) |
| **05-asset-collage** | [project](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/05-asset-collage/05-asset-collage.pgd.json) | [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/05-asset-collage/05-asset-collage.png) | [actions](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/05-asset-collage/actions.md) | [shot](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/05-asset-collage/screenshot.png) |
| **06-gradient** | [project](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/06-gradient/06-gradient.pgd.json) | [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/06-gradient/06-gradient.png) | [actions](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/06-gradient/actions.md) | [shot](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/06-gradient/screenshot.png) |
| **07-image-edit** | [project](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/07-image-edit/07-image-edit.pgd.json) | [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/07-image-edit/07-image-edit.png) | [actions](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/07-image-edit/actions.md) | [shot](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/07-image-edit/screenshot.png) |
| **08-event-card** | [project](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/08-event-card/08-event-card.pgd.json) | [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/08-event-card/08-event-card.png) | [actions](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/08-event-card/actions.md) | [shot](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/08-event-card/screenshot.png) |
| **09-star-field** | [project](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/09-star-field/09-star-field.pgd.json) | [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/09-star-field/09-star-field.png) | [actions](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/09-star-field/actions.md) | [shot](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/09-star-field/screenshot.png) |
| **10-rosette-mandala** | [project](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/10-rosette-mandala/10-rosette-mandala.pgd.json) | [PNG](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/10-rosette-mandala/10-rosette-mandala.png) | [actions](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/10-rosette-mandala/actions.md) | [shot](https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/10-rosette-mandala/screenshot.png) |

پروژه‌ی نمونه‌ی Start Screen: 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/examples/manual-created/sample-studio-poster.pgd.json

## ۶) استودیوی دستی — سورس و تست

| بخش | فایل | لینک |
| --- | --- | --- |
| UI | `manual-studio/index.html` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/manual-studio/index.html |
| استایل | `manual-studio/css/studio.css` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/manual-studio/css/studio.css |
| هسته/ذخیره/اکسپورت | `manual-studio/js/app.js` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/manual-studio/js/app.js |
| منوها/دیالوگ‌ها/خط‌کش | `manual-studio/js/ui.js` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/manual-studio/js/ui.js |
| پنل لایه‌ها | `manual-studio/js/layers.js` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/manual-studio/js/layers.js |
| فیلتر تصویر/crop | `manual-studio/js/imagefx.js` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/manual-studio/js/imagefx.js |
| پالت/گرادیان/eyedropper | `manual-studio/js/color.js` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/manual-studio/js/color.js |
| پل miniPaint/SVG-Edit | `manual-studio/js/bridges.js` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/manual-studio/js/bridges.js |
| فونت‌ها | `manual-studio/js/fonts.js` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/manual-studio/js/fonts.js |
| کتابخانه دارایی | `manual-studio/js/assets.js` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/manual-studio/js/assets.js |
| ۱۸ مولد الگو | `manual-studio/js/generators.js` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/manual-studio/js/generators.js |
| تست GUI کامل | `tests/manual-studio/gui_test.py` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/tests/manual-studio/gui_test.py |
| سازنده‌ی طرح‌های دستی | `tests/manual-studio/manual_samples.py` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/tests/manual-studio/manual_samples.py |
| گزارش تست GUI | `tests/manual-studio/reports/gui-report.json` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/tests/manual-studio/reports/gui-report.json |

## ۷) سرورها و لانچرهای ویندوز

| فایل | نقش | لینک |
| --- | --- | --- |
| لانچر اصلی — ریشه، مستقل از cwd، PS 5.1 | `Start-Studio.ps1` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/Start-Studio.ps1 |
| همان لانچر از داخل پوشه‌ی استودیو | `manual-studio/Start-Studio.ps1` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/manual-studio/Start-Studio.ps1 |
| دابل‌کلیک cmd | `Start-Studio.cmd` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/Start-Studio.cmd |
| سرور Node بدون وابستگی (loopback + guard) | `tools/serve.mjs` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/tools/serve.mjs |
| سرور Python (py -3/python) | `tools/serve.py` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/tools/serve.py |
| fallback HttpListener با توضیح URL-ACL | `tools/serve.ps1` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/tools/serve.ps1 |
| گزارش محیط PASS/WARNING/FAIL/ACTION | `tools/windows/check-environment.ps1` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/tools/windows/check-environment.ps1 |
| تست‌های ایجنت | `tools/windows/test-agent.ps1` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/tools/windows/test-agent.ps1 |
| تست GUI استودیو | `tools/windows/test-studio.ps1` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/tools/windows/test-studio.ps1 |
| QA پوسترها | `tools/windows/test-posters.ps1` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/tools/windows/test-posters.ps1 |
| نصب محلی بدون admin | `tools/windows/install.ps1` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/tools/windows/install.ps1 |
| بیلد قابل‌حمل | `tools/windows/build.ps1` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/tools/windows/build.ps1 |

## ۸) ایجنت (محصول A) — زنده روی main

| بخش | لینک |
| --- | --- |
| SKILL.md ایجنت | 🟢 https://github.com/kiarash65/persian-graphic-designer/blob/main/agent/SKILL.md |
| موتور رندر | 🟢 https://github.com/kiarash65/persian-graphic-designer/tree/main/agent/engine/rendering |
| AntiAlgorithm | 🟢 https://github.com/kiarash65/persian-graphic-designer/tree/main/agent/scripts/antialgorithm |
| مولد الگوها | 🟢 https://github.com/kiarash65/persian-graphic-designer/tree/main/agent/scripts/patterns |
| اعتبارسنج‌ها | 🟢 https://github.com/kiarash65/persian-graphic-designer/tree/main/agent/scripts/validate |
| کاتالوگ فونت‌ها | 🟢 https://github.com/kiarash65/persian-graphic-designer/blob/main/resources/metadata/fonts.json |
| fonts.css رندر | 🟢 https://github.com/kiarash65/persian-graphic-designer/blob/main/agent/engine/rendering/fonts.css |
| نمونه‌های ایجنت ۰۱–۱۲ | 🟢 https://github.com/kiarash65/persian-graphic-designer/tree/main/examples/agent-generated |

| نسخه‌ی v3 اسکریپت‌های AA (seed --only/--seed، بزیه) | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/agent/scripts/antialgorithm/seed.py · https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/agent/scripts/antialgorithm/rough.py |

## ۹) شواهد تست — آخرین اجرا (2026-12-18)

| تست | نتیجه | فایل/مسیر | لینک |
| --- | --- | --- | --- |
| pytest ایجنت+فونت | **26/26** | `tests/agent/` | 🟡 https://github.com/kiarash65/persian-graphic-designer/tree/repair/windows-studio-quality/tests/agent |
| AntiAlgorithm | **5/5** | `tests/agent/antialgorithm/test_antialgorithm.py` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/tests/agent/antialgorithm/test_antialgorithm.py |
| RTL رندرشده | **12/12** | `tests/agent/rtl/` | 🟡 https://github.com/kiarash65/persian-graphic-designer/tree/repair/windows-studio-quality/tests/agent/rtl |
| visual gate | **15/15** | `tests/agent/visual/` | 🟡 https://github.com/kiarash65/persian-graphic-designer/tree/repair/windows-studio-quality/tests/agent/visual |
| فونت‌ها | **PASS** | `agent/scripts/fonts/validate_fonts.py` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/agent/scripts/fonts/validate_fonts.py |
| QA پوسترها | **30/30** | `tests/agent/posters/poster_qa.py` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/tests/agent/posters/poster_qa.py |
| GUI استودیو | **18/18، صفر خطای کنسول** | `tests/manual-studio/reports/gui-report.json` | 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/tests/manual-studio/reports/gui-report.json |

## ۱۰) نقطه‌ی ابهام اصلی — صداقت ویندوز

`.ps1`ها فقط syntax-review شدند (سندباکس لینوکسی، بدون pwsh). serve.mjs/serve.py و
تمام تست‌ها واقعاً اجرا شدند. ادعای «تست‌شده در PowerShell 5.1 ویندوز» فقط بعد از
اولین اجرای `Test-All.ps1` توسط شما معتبر می‌شود — جزئیات: گزارش LIMITATIONS بخش E.

→ 🟡 https://github.com/kiarash65/persian-graphic-designer/blob/repair/windows-studio-quality/docs/LIMITATIONS.md

---

*این فایل توسط اسکریپت `build_full_report.py` تولید شده و لینک‌ها از ساخت واقعی مخزن ساخته می‌شوند — نه از حافظه.*
