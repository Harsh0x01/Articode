$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent (Split-Path -Parent $PSCommandPath)

Write-Host "=== Articode Publish ===" -ForegroundColor Cyan

# Build extension
Set-Location "$Root\articode-extension"
npm run compile

# Package .vsix
npx vsce package
Write-Host "VSIX package created." -ForegroundColor Green
