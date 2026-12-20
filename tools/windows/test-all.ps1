# test-all.ps1 - full test run; used locally AND by the windows-latest CI job.
# Runs the three real wrappers and FAILS (nonzero exit) if any step failed.
$ErrorActionPreference = "Continue"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
Set-Location $root
$codes = @()
& (Join-Path $PSScriptRoot "test-agent.ps1");   $codes += $LASTEXITCODE
& (Join-Path $PSScriptRoot "test-studio.ps1");  $codes += $LASTEXITCODE
& (Join-Path $PSScriptRoot "test-posters.ps1"); $codes += $LASTEXITCODE
python agent/scripts/validate/check_consultant_review.py --all; $codes += $LASTEXITCODE
Write-Host "=== wrapper exit codes: agent=$($codes[0]) studio=$($codes[1]) posters=$($codes[2]) ==="
if ($codes -contains $null -or ($codes | Where-Object { $_ -ne 0 }).Count -gt 0) {
    Write-Host "=== test run FAILED ===" -ForegroundColor Red
    exit 1
}
Write-Host "=== test run PASSED - evidence in tests/*/reports and examples/gallery ==="
exit 0
