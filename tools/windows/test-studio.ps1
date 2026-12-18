# test-studio.ps1 - Manual Studio GUI tests (real browser, local server).
# Exit code: 0 = all GUI steps passed, 1 = any failure (consumed by
# test-all.ps1 and by CI; failures can no longer be swallowed).
$ErrorActionPreference = "Continue"
$env:PYTHONUTF8 = "1"  # Windows consoles: UTF-8 file/stdio defaults
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
Set-Location $root
function Get-Py {
    foreach ($c in @("python", "py -3")) {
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
$rc = $LASTEXITCODE
if ($rc -ne 0) {
    Write-Host "studio GUI tests FAILED (exit $rc)" -ForegroundColor Red
    cmd /c "exit 1"
    return
}
cmd /c "exit 0"
Write-Host "studio GUI tests PASSED - evidence: tests/manual-studio/reports/gui-report.json + tests/manual-studio/screenshots/"
