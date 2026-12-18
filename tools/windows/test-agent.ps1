# test-agent.ps1 - agent-side local tests (pytest, RTL suite, visual gate, fonts).
$ErrorActionPreference = "Continue"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
Set-Location $root
function Get-Py {
    foreach ($c in @("py -3", "python", "python3")) {
        try {
            Invoke-Expression "$c --version" 2>$null | Out-Null
            if ($LASTEXITCODE -eq 0) { return $c }
        } catch { }
    }
    return $null
}
$py = Get-Py
if ($py -eq $null) { Write-Host "FAIL: no Python found" -ForegroundColor Red; exit 1 }
Write-Host "Python: $py"
Write-Host "--- pytest (unit + fonts) ---"
Invoke-Expression "$py -m pytest tests/agent/unit tests/agent/fonts -q"
Write-Host "--- rendered RTL bidi cases ---"
Invoke-Expression "$py tests/agent/rtl/render_rtl_cases.py"
Write-Host "--- visual gate over agent samples/gallery ---"
Invoke-Expression "$py tests/agent/visual/run_visual_checks.py"
Write-Host "--- font catalog validation ---"
Invoke-Expression "$py agent/scripts/fonts/validate_fonts.py"
Write-Host "--- AntiAlgorithm unit checks ---"
Invoke-Expression "$py -m pytest tests/agent/antialgorithm -q"
Write-Host "Evidence: tests/agent/reports/*.json"
