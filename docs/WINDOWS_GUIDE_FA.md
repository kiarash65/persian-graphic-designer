# راهنمای ویندوز (فارسی) — دقیق و گام‌به‌گام

## شروع سریع استودیو (بدون دانش فنی)

1. باز کردن **Windows PowerShell** (نسخه‌ی ۵٫۱ ویندوز ۱۰/۱۱ کافی است — نیازی به PowerShell 7 نیست).
2. رفتن به پوشه‌ی مخزن:
   ```powershell
   cd C:\Users\ASUS\Desktop\persian-graphic-designer
   ```
3. اجرا:
   ```powershell
   .\Start-Studio.ps1
   ```
   یا از داخل پوشه‌ی manual-studio:
   ```powershell
   cd manual-studio
   .\Start-Studio.ps1
   ```
   یا دوبار کلیک روی `Start-Studio.cmd`. یا:
   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File .\Start-Studio.ps1
   ```
4. مرورگر روی `http://127.0.0.1:8077/manual-studio/` باز می‌شود. با Ctrl+C سرور می‌ایستد.

**خطای اجرای اسکریپت** (`running scripts is disabled`):
```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```
(نیازی به Administrator نیست.)

**پورت 8077 اشغال بود:** پیام می‌گوید کدام پروسه اشغال کرده؛ با `-Port 8078` اجرا کنید.

## نصب پیش‌نیازها (برای تست‌ها و ایجنت)

```powershell
.\Install.ps1
```
Python را پیدا می‌کند (`py -3` ← `python` ← `python3`) و پکیج‌های QA و Playwright/Chromium
را در سطح کاربر نصب می‌کند (بدون Administrator، بدون دستکاری متغیرهای سراسری).

## اجرای کامل تست‌ها به‌صورت محلی (بدون GitHub Actions)

```powershell
.\Test-All.ps1
.\tools\windows\test-agent.ps1     # pytest + RTL + visual gate + فونت‌ها + AntiAlgorithm
.\tools\windows\test-studio.ps1    # تست GUI استودیو با مرورگر واقعی
.\tools\windows\test-posters.ps1   # QA سی پوستر گالری
.\tools\windows\check-environment.ps1
.\Build.ps1                        # نسخه‌ی قابل‌حمل در build\studio-local
```

## خطاهای رایج

| خطا | علت | راه‌حل |
| --- | --- | --- |
| `python3 is not recognized` | ویندوز python3 ندارد | از `.\Start-Studio.ps1` استفاده کنید (خودش py -3/python را پیدا می‌کند) |
| `tools/serve.py not found` | نسخه‌ی قدیمی مخزن (tools/ ایگنور شده بود) | این نسخه فایل‌ها را دارد؛ آخرین کامیت برنچ را بگیرید |
| HttpListener access error | URL ACL ویندوز | نیازی نیست: سرور Node یا Python خودکار انتخاب می‌شوند |
| فونت‌های شخصی دیده نمی‌شوند | در incoming نیستند | فایل‌ها در `resources/fonts/incoming/` ← `py -3 agent/scripts/fonts/import_font.py resources/fonts/incoming/` ← `py -3 tools/build_fonts_json.py` ← رفرش استودیو |

## حریم خصوصی

همه‌چیز محلی است؛ هیچ درخواست شبکه‌ای به بیرون، هیچ تلمتری، هیچ AI.
