# Root wrapper: local installer (no admin, no global env changes).
& (Join-Path $PSScriptRoot "tools\windows\install.ps1") @args
