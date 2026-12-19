# Installs everything the project needs. Safe to run again.
$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot -Parent
$env:UV_CACHE_DIR = Join-Path $root '.cache\uv'

function Assert-LastExit([string]$What) {
    if ($LASTEXITCODE -ne 0) { throw "$What failed (exit code $LASTEXITCODE)." }
}

if (-not (Get-Command node -ErrorAction SilentlyContinue)) {
    throw 'Node.js is missing. Install version 24 from https://nodejs.org, then reopen PowerShell.'
}
$python = $null
if (Get-Command py -ErrorAction SilentlyContinue) { $python = & py -3.11 --version }
if (-not $python) {
    throw 'Python 3.11 is missing. Install it from https://www.python.org/downloads, then reopen PowerShell.'
}
Write-Host "Using $python and Node $(& node --version)"

& py -3.11 -c "import importlib.util, sys; sys.exit(importlib.util.find_spec('uv') is None)"
if ($LASTEXITCODE -ne 0) {
    & py -3.11 -m pip install uv
    Assert-LastExit 'Installing uv'
}

Push-Location (Join-Path $root 'api')
try { & py -3.11 -m uv sync --locked; Assert-LastExit 'Installing API packages' } finally { Pop-Location }

Push-Location (Join-Path $root 'web')
try { & npm.cmd ci --no-fund; Assert-LastExit 'Installing web packages' } finally { Pop-Location }

Write-Host 'Setup finished. Start the site with .\scripts\dev.ps1' -ForegroundColor Green
