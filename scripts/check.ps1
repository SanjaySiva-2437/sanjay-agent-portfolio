# Runs the same checks as CI. Run it before pushing.
$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot -Parent
$env:UV_CACHE_DIR = Join-Path $root '.cache\uv'
$failed = @()

function Invoke-Check([string]$Name, [string]$Folder, [scriptblock]$Command) {
    Write-Host "`n== $Name" -ForegroundColor Cyan
    Push-Location (Join-Path $root $Folder)
    try { & $Command } finally { Pop-Location }
    if ($LASTEXITCODE -ne 0) { $script:failed += $Name }
}

Invoke-Check 'API lockfile' 'api' { & py -3.11 -m uv lock --check }
Invoke-Check 'API format' 'api' { & .\.venv\Scripts\python.exe -m ruff format --check . }
Invoke-Check 'API lint' 'api' { & .\.venv\Scripts\python.exe -m ruff check . }
Invoke-Check 'API tests' 'api' { & .\.venv\Scripts\python.exe -m pytest -q }
Invoke-Check 'Web lint' 'web' { & npm.cmd run lint }
Invoke-Check 'Web types' 'web' { & npm.cmd run typecheck }
Invoke-Check 'Web tests' 'web' { & npm.cmd test }
Invoke-Check 'Web build' 'web' { & npm.cmd run build }

if ($failed) {
    Write-Host "`nFailed: $($failed -join ', ')" -ForegroundColor Red
    exit 1
}
Write-Host "`nAll checks passed." -ForegroundColor Green
exit 0
