$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent (Split-Path -Parent $PSCommandPath)
$Venv = "$env:USERPROFILE\.articode\venv"

Write-Host "=== Articode Dev ===" -ForegroundColor Cyan

# Start Python sidecar
Write-Host "Starting Python sidecar on port 9124..." -ForegroundColor Yellow
$Job = Start-Job -ScriptBlock {
  param($Venv, $Root)
  $env:PATH = "$Venv\Scripts;$env:PATH"
  Set-Location "$Root\articode-server"
  python -m uvicorn src.main:app --reload --host 127.0.0.1 --port 9124
} -ArgumentList $Venv, $Root

Write-Host "Sidecar started in background job." -ForegroundColor Green
Write-Host "Opening VS Code extension dev host..." -ForegroundColor Yellow
Set-Location "$Root\articode-extension"
code .

Write-Host ""
Write-Host "To stop sidecar: Stop-Job -Id $($Job.Id)" -ForegroundColor Cyan
