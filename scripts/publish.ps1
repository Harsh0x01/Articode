$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent (Split-Path -Parent $PSCommandPath)

Write-Host "=== Articode Publish ===" -ForegroundColor Cyan

Set-Location "$Root\articode-extension"

# Package .vsix (builds via vscode:prepublish)
npx @vscode/vsce package
Write-Host "VSIX package created." -ForegroundColor Green

# Publish to marketplace (requires publisher token)
# npx @vscode/vsce publish
# Write-Host "Published to VS Code Marketplace." -ForegroundColor Green
