@echo off
rem Launch the Manual Studio from inside manual-studio\ (double-click friendly).
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0Start-Studio.ps1" %*
