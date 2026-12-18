# test-studio.ps1 - Manual Studio GUI tests (real browser, local server, no CI).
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
Invoke-Expression "$py tests/manual-studio/gui_test.py"
Write-Host "Evidence: tests/manual-studio/reports/gui-report.json + tests/manual-studio/screenshots/"
