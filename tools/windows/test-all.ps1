# test-all.ps1 - full LOCAL test run (no GitHub Actions anywhere).
$ErrorActionPreference = "Continue"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
Set-Location $root
& (Join-Path $PSScriptRoot "test-agent.ps1")
& (Join-Path $PSScriptRoot "test-studio.ps1")
& (Join-Path $PSScriptRoot "test-posters.ps1")
Write-Host "=== local test run complete - evidence in tests/*/reports and examples/gallery ==="
