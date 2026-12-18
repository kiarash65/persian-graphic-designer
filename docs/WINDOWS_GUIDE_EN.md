# Windows Guide (EN)

## Quick start

```powershell
cd C:\path\to\persian-graphic-designer
.\Start-Studio.ps1
# or from inside manual-studio\:
cd manual-studio; .\Start-Studio.ps1
# or double-click Start-Studio.cmd
```

- Server priority: Node.js → Python (`py -3` / `python`) → PowerShell HttpListener fallback.
- URL: `http://127.0.0.1:8077/manual-studio/` · `Ctrl+C` stops it.
- Port busy? The launcher names the process; use `-Port 8078`.

## Install / test / build (local only — no GitHub Actions)

```powershell
.\Install.ps1     # user-scope deps, Playwright Chromium, font validation
.\Test-All.ps1    # agent + studio + posters suites
.\tools\windows\check-environment.ps1
.\Build.ps1       # portable copy under build\studio-local
```

## Notes

- PowerShell 5.1 syntax throughout (no PS7-only features, no WSL, no Docker, no admin).
- The Studio UI is English/LTR; Persian poster content is fully supported inside the canvas.
- Runtime vs build: **users** need nothing but a browser + this repo; **developers** running tests need Python + Playwright (Install.ps1) and optionally Node.
