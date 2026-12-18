# test-agent.ps1 - agent-side local tests (pytest, RTL suite, visual gate, fonts).
# Exit code: 0 = every step passed, 1 = at least one step failed (consumed by
# test-all.ps1 and by CI; a failing step can no longer be swallowed).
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
$global:TESTS_FAILED = $false
function Run-Step($title, $cmd) {
    Write-Host "--- $title ---"
    Invoke-Expression $cmd
    $rc = $LASTEXITCODE
    if ($rc -ne 0) {
        $global:TESTS_FAILED = $true
        Write-Host "STEP FAILED: $title (exit $rc)" -ForegroundColor Red
    }
}
$py = Get-Py
if ($py -eq $null) { Write-Host "FAIL: no Python found" -ForegroundColor Red; exit 1 }
Write-Host "Python: $py"
Run-Step "pytest (unit + fonts)"        "$py -m pytest tests/agent/unit tests/agent/fonts -q"
Run-Step "rendered RTL bidi cases"      "$py tests/agent/rtl/render_rtl_cases.py"
Run-Step "visual gate samples/gallery"  "$py tests/agent/visual/run_visual_checks.py"
Run-Step "font catalog validation"      "$py agent/scripts/fonts/validate_fonts.py"
Run-Step "AntiAlgorithm unit checks"    "$py -m pytest tests/agent/antialgorithm -q"
if ($global:TESTS_FAILED) {
    Write-Host "agent tests FAILED" -ForegroundColor Red
    cmd /c "exit 1"
    return
}
cmd /c "exit 0"
Write-Host "agent tests PASSED - evidence: tests/agent/reports/*.json"
