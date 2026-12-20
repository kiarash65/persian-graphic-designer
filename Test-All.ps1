# Root wrapper: full local test suite. See tools/windows/test-all.ps1
& (Join-Path $PSScriptRoot "tools\windows\test-all.ps1") @args
exit $LASTEXITCODE
