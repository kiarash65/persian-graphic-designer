# Start-Studio.ps1 (manual-studio copy) — delegates to the repository-root
# launcher so BOTH of these work identically:
#   PS C:\...\persian-graphic-designer\>            .\Start-Studio.ps1
#   PS C:\...\persian-graphic-designer\manual-studio\> .\Start-Studio.ps1
param(
    [int]$Port = 8077,
    [switch]$NoBrowser
)

$rootLauncher = Join-Path $PSScriptRoot "..\Start-Studio.ps1"
if (-not (Test-Path $rootLauncher)) {
    Write-Host "ERROR: root launcher not found at $rootLauncher" -ForegroundColor Red
    Write-Host "This script must stay inside the repository at manual-studio\Start-Studio.ps1"
    exit 1
}

& $rootLauncher -Port $Port -NoBrowser:$NoBrowser
