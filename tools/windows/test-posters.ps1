# test-posters.ps1 - QA over every gallery poster + SVG checks.
# Exit code: 0 = every check passed, 1 = any failure (consumed by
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
Run-Step "visual gate (SVG/PNG)"  "$py tests/agent/visual/run_visual_checks.py"
Run-Step "poster QA (30 posters)" "$py tests/agent/posters/poster_qa.py"
if ($global:TESTS_FAILED) {
    Write-Host "poster tests FAILED" -ForegroundColor Red
    cmd /c "exit 1"
    return
}
cmd /c "exit 0"
Write-Host "poster tests PASSED - evidence: examples/gallery/*/qa-report.json"
