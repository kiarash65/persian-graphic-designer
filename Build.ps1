# Root wrapper: validate + prepare local portable build. See tools/windows/build.ps1
& (Join-Path $PSScriptRoot "tools\windows\build.ps1") @args
