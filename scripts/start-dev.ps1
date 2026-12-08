param(
  [switch]$SkipDocker
)

$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root

if (-not $SkipDocker) {
  docker compose up -d --build
  Write-Host "Waiting for API health..."
  $ok = $false
  for ($i = 0; $i -lt 30; $i++) {
    try {
      $health = Invoke-RestMethod "http://127.0.0.1:8000/health"
      if ($health.status -eq "ok") { $ok = $true; break }
    } catch { Start-Sleep -Seconds 2 }
  }
  if (-not $ok) { throw "API health check failed" }
  Write-Host "API healthy"
}

$env:API_BASE_URL = "http://127.0.0.1:8000"
$env:NEXT_PUBLIC_API_BASE_URL = "http://127.0.0.1:8000"
Set-Location "$Root\frontend"
if (-not (Test-Path "node_modules")) { npm install }
npm run dev
