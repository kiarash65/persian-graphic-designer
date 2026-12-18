@echo off
rem Double-click / cmd launcher for the Manual Studio (Windows).
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0Start-Studio.ps1" %*
