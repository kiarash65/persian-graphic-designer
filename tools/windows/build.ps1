# build.ps1 - prepare a local, portable copy of the Studio + shared resources.
param([string]$Out = "build\studio-local")
$ErrorActionPreference = "Continue"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
Set-Location $root
$dest = Join-Path $root $Out
New-Item -ItemType Directory -Force -Path $dest | Out-Null
Copy-Item -Recurse -Force (Join-Path $root "manual-studio") $dest
Copy-Item -Recurse -Force (Join-Path $root "resources") $dest
Copy-Item -Recurse -Force (Join-Path $root "tools") (Join-Path $dest "tools")
Copy-Item -Force (Join-Path $root "Start-Studio.ps1") $dest
Copy-Item -Force (Join-Path $root "Start-Studio.cmd") $dest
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
    Invoke-Expression "$py tools\build_fonts_json.py"
    Write-Host "fonts.json regenerated."
}
Write-Host "Portable build ready at: $dest"
Write-Host "The repo's own .\Start-Studio.ps1 remains the primary way to run."
