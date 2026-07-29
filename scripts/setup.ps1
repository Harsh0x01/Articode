$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent (Split-Path -Parent $PSCommandPath)

Write-Host "=== Articode Setup ===" -ForegroundColor Cyan

# Step 1: Create Python venv and install deps
Write-Host "[1/3] Setting up Python sidecar..." -ForegroundColor Yellow
$Venv = "$env:USERPROFILE\.articode\venv"
if (-not (Test-Path "$Venv\Scripts\python.exe")) {
  python -m venv $Venv
}
& "$Venv\Scripts\pip" install -r "$Root\articode-server\requirements.txt"
Write-Host "  Python deps installed." -ForegroundColor Green

# Step 2: Install extension deps
Write-Host "[2/3] Setting up VS Code extension..." -ForegroundColor Yellow
Set-Location "$Root\articode-extension"
npm install
npm run compile
Write-Host "  Extension built." -ForegroundColor Green

# Step 3: Launch
Write-Host "[3/3] Ready!" -ForegroundColor Yellow
Write-Host ""
Write-Host "To start developing:" -ForegroundColor Cyan
Write-Host "  .\scripts\dev.ps1" -ForegroundColor White
Write-Host ""
Write-Host "Or manually:" -ForegroundColor Cyan
Write-Host "  1. Start sidecar: python -m uvicorn src.main:app --reload --port 9124 (in articode-server/)" -ForegroundColor White
Write-Host "  2. Press F5 in VS Code to launch extension dev host" -ForegroundColor White
