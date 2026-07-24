@echo off
cd /d "%~dp0"
echo Starting AuraEngine Demo...
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0dev-run.ps1"
if errorlevel 1 (
  echo.
  echo Failed. Exit code %errorlevel%
  pause
)
