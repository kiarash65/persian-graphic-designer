# LOCAL_TESTING — no GitHub Actions anywhere

The v3 brief removed CI; `.github/workflows/` is deleted. All evidence is local.

## Windows (PowerShell 5.1)
```powershell
.\Test-All.ps1
```
runs: agent pytest → RTL bidi rendered suite → visual gate → fonts →
AntiAlgorithm suite → Studio GUI (real Chromium) → poster QA.

## This Linux sandbox (equivalent cross-platform run)
```
python3 -m pytest tests/agent/unit tests/agent/fonts -q            # 21/21
python3 -m pytest tests/agent/antialgorithm -q                      # 5/5
python3 tests/agent/rtl/render_rtl_cases.py                         # 12/12 + visual
python3 tests/agent/visual/run_visual_checks.py                     # 15/15 (incl. gallery)
python3 agent/scripts/fonts/validate_fonts.py                       # PASS
python3 tests/agent/posters/poster_qa.py                            # 30/30
python3 tests/manual-studio/gui_test.py                             # 18/18, 0 console errors
```
Reports: `tests/agent/reports/`, `tests/manual-studio/reports/`, `examples/gallery/*/qa-report.json`.

## Honesty note
The .ps1 launchers were **syntax-reviewed, not executed** (this sandbox has no
PowerShell). serve.mjs and serve.py WERE executed here. Windows PASS claims must
wait for the user's first real `Test-All.ps1` run — see LIMITATIONS section E.
