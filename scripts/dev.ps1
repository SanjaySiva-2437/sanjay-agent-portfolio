# Runs the API (port 8000) and the website (port 3000) together. Ctrl+C stops both.
$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot -Parent
$python = Join-Path $root 'api\.venv\Scripts\python.exe'

if (-not (Test-Path $python) -or -not (Test-Path (Join-Path $root 'web\node_modules'))) {
    throw 'Packages are not installed yet. Run .\scripts\setup.ps1 first.'
}

$api = Start-Process $python -PassThru -NoNewWindow -WorkingDirectory (Join-Path $root 'api') `
    -ArgumentList '-m', 'uvicorn', 'app.main:app', '--reload', '--port', '8000'
try {
    Push-Location (Join-Path $root 'web')
    & npm.cmd run dev
}
finally {
    Pop-Location
    # /T also stops the worker process that --reload starts.
    if (-not $api.HasExited) { & taskkill.exe /PID $api.Id /T /F | Out-Null }
}
