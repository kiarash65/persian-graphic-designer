# test-posters.ps1 - QA over every gallery poster + SVG checks.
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
Invoke-Expression "$py tests/agent/visual/run_visual_checks.py"
Invoke-Expression "$py tests/agent/posters/poster_qa.py"
Write-Host "Evidence: examples/gallery/*/qa-report.json"
