# install.ps1 - local installer (no admin; never edits global env vars automatically).
$ErrorActionPreference = "Continue"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
Set-Location $root
Write-Host "=== persian-graphic-designer local install ==="
& (Join-Path $PSScriptRoot "check-environment.ps1")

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
if ($py -ne $null) {
    Write-Host "Installing Python dependencies (user scope - no admin)..."
    Invoke-Expression "$py -m pip install --user fonttools pyyaml pillow playwright pytest"
    Write-Host "Installing Chromium for Playwright (one-time download)..."
    Invoke-Expression "$py -m playwright install chromium"
    Write-Host "Validating fonts and asset catalog..."
    Invoke-Expression "$py agent\scripts\fonts\validate_fonts.py"
} else {
    Write-Host "Python was not found - install Python 3.11+ first (see check-environment)." -ForegroundColor Yellow
    Write-Host "The Manual Studio itself can still run without Python: .\Start-Studio.ps1"
}
Write-Host "Install finished. Launch the Studio with .\Start-Studio.ps1"
