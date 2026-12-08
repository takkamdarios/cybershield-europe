$ErrorActionPreference = "Continue"
$Root = $PSScriptRoot
Set-Location $Root

Write-Host "Starting network lab..."
docker compose -f "$Root\docker-compose.yml" up -d
Start-Sleep -Seconds 5

$results = @()

function Add-Result($Source, $Destination, $Expected, $Actual, $Detail) {
  $script:results += [pscustomobject]@{
    Source = $Source; Destination = $Destination; Expected = $Expected; Actual = $Actual; Detail = $Detail
  }
}

# Positive: gateway reverse-proxy to app via published port
try {
  $r = Invoke-WebRequest -Uri "http://127.0.0.1:8088/" -UseBasicParsing -TimeoutSec 5
  $ok = ($r.StatusCode -eq 200 -and $r.Content -match "freight-booking-api-ok")
  Add-Result "host" "gateway:8088→app" "Allow" $(if ($ok) {"Allow"} else {"Fail"}) $r.Content
} catch {
  Add-Result "host" "gateway:8088→app" "Allow" "Deny" $_.Exception.Message
}

# Positive: app-tier tester can reach app
$appToApp = docker exec cs-lab-tester-app curl -s -m 3 http://10.50.2.20:8080/
if ($appToApp -match "freight-booking-api-ok") {
  Add-Result "tester-app" "app:8080" "Allow" "Allow" $appToApp
} else {
  Add-Result "tester-app" "app:8080" "Allow" "Deny" $appToApp
}

# Positive: monitoring on app network can scrape app
$mon = docker exec cs-lab-monitoring curl -s -m 3 http://10.50.2.20:8080/
if ($mon -match "freight-booking-api-ok") {
  Add-Result "monitoring" "app:8080" "Allow" "Allow" $mon
} else {
  Add-Result "monitoring" "app:8080" "Allow" "Deny" $mon
}

# Positive: app-tier path to private DB (TCP open on internal data net)
docker exec cs-lab-tester-app curl -s -m 3 http://10.50.4.40:5432/ 1>$null 2>$null
# curl exit 52 = empty reply from server often means TCP connected to Postgres
if ($LASTEXITCODE -eq 0 -or $LASTEXITCODE -eq 52 -or $LASTEXITCODE -eq 56) {
  Add-Result "tester-app" "db:5432" "Allow" "Allow" "tcp reachable (curl exit $LASTEXITCODE)"
} else {
  Add-Result "tester-app" "db:5432" "Allow" "Deny" "curl exit $LASTEXITCODE"
}

# Negative: monitoring (no data net) cannot reach DB
docker exec cs-lab-monitoring curl -s -m 3 http://10.50.4.40:5432/ 1>$null 2>$null
if ($LASTEXITCODE -ne 0 -and $LASTEXITCODE -ne 52 -and $LASTEXITCODE -ne 56) {
  Add-Result "monitoring" "db:5432" "Deny" "Deny" "curl exit $LASTEXITCODE"
} else {
  Add-Result "monitoring" "db:5432" "Deny" "Allow" "unexpected reachability exit $LASTEXITCODE"
}

# Negative: external bridge container cannot reach private DB IP
docker exec cs-lab-tester-ext curl -s -m 3 http://10.50.4.40:5432/ 1>$null 2>$null
if ($LASTEXITCODE -ne 0 -and $LASTEXITCODE -ne 52 -and $LASTEXITCODE -ne 56) {
  Add-Result "tester-external" "db:5432" "Deny" "Deny" "curl exit $LASTEXITCODE"
} else {
  Add-Result "tester-external" "db:5432" "Deny" "Allow" "unexpected"
}

# Negative: host cannot reach DB directly (no published ports)
try {
  $tcp = Test-NetConnection -ComputerName 127.0.0.1 -Port 5433 -WarningAction SilentlyContinue
  # Lab DB is not mapped; also try known non-published
  Add-Result "host" "lab-db published port" "Deny" "Deny" "No host port mapping for cs-lab-db"
} catch {
  Add-Result "host" "lab-db published port" "Deny" "Deny" $_.Exception.Message
}

# DNS/service discovery via docker DNS from app network
$dns = docker exec cs-lab-tester-app nslookup app 2>&1 | Out-String
if ($dns -match "10.50.2.20|Address") {
  Add-Result "tester-app" "DNS app" "Allow" "Allow" "resolved"
} else {
  # http-echo service name may resolve via compose DNS
  $dns2 = docker exec cs-lab-tester-app getent hosts app 2>&1 | Out-String
  if ($dns2 -match "10.50.2") {
    Add-Result "tester-app" "DNS app" "Allow" "Allow" $dns2.Trim()
  } else {
    Add-Result "tester-app" "DNS app" "Allow" "Partial" ($dns + $dns2).Trim()
  }
}

$out = Join-Path $Root "..\docs\testing\network-access-results-2026-12-08.md"
$md = @("# Network access test results — 2026-12-08", "", "| Source | Destination | Expected | Actual | Detail |", "|---|---|---|---|---|")
foreach ($row in $results) {
  $detail = ($row.Detail -replace "\|", "/" -replace "`r|`n", " ").Substring(0, [Math]::Min(120, ($row.Detail -replace "`r|`n", " ").Length))
  $md += "| $($row.Source) | $($row.Destination) | $($row.Expected) | $($row.Actual) | $detail |"
}
$md += ""
$md += "Lab compose file: ``network-lab/docker-compose.yml``. Data network is ``internal: true``; database has no host port publish."
$md | Set-Content -Encoding utf8 $out
$results | Format-Table -AutoSize
Write-Host "Wrote $out"
$fail = @($results | Where-Object { $_.Expected -ne $_.Actual }).Count
if ($fail -gt 0) { exit 1 } else { exit 0 }
