$ErrorActionPreference = "Stop"

Set-Location -Path (Split-Path -Parent $MyInvocation.MyCommand.Path)

Write-Host "Creating/using virtual environment..." -ForegroundColor Cyan
if (-not (Test-Path ".\.venv")) {
  python -m venv .venv
}

& .\.venv\Scripts\python.exe -m pip install --upgrade pip

Write-Host "Installing dependencies..." -ForegroundColor Cyan
& .\.venv\Scripts\python.exe -m pip install -r .\requirements.txt

Write-Host "Generating app icon (app.ico)..." -ForegroundColor Cyan
& .\.venv\Scripts\python.exe .\make_icon.py

Write-Host "Building EXE with PyInstaller..." -ForegroundColor Cyan
& .\.venv\Scripts\python.exe -m PyInstaller `
  --noconfirm `
  --clean `
  --onefile `
  --windowed `
  --name "UniversalTranslator" `
  --icon ".\app.ico" `
  .\translator_gui.py

Write-Host ""
Write-Host "Done." -ForegroundColor Green
Write-Host "Your EXE is here: dist\UniversalTranslator.exe" -ForegroundColor Green

