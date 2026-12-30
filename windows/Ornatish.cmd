@echo off
if not exist "%~dp0klaviatura.ps1" (
  echo Avval arxivni oching: ustiga ong tugmani bosib, Extract All ni tanlang.
  pause
  exit /b 1
)
"%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe" -NoProfile -ExecutionPolicy Bypass -File "%~dp0klaviatura.ps1" -Amal Ornatish
