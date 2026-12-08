$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root
docker compose down
Write-Host "Compose stack stopped. Stop the frontend terminal with Ctrl+C if still running."
