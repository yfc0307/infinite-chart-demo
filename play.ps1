param([int]$Port = 8765, [switch]$NoBrowser)
$ErrorActionPreference = 'Stop'
$demoPython = Join-Path $PSScriptRoot '.venv\Scripts\python.exe'
if (-not (Test-Path -LiteralPath $demoPython)) {
    throw 'Run py -3.11 setup_demo.py in this folder first.'
}
$demoArguments = @((Join-Path $PSScriptRoot 'demo.py'), '--port', "$Port")
if ($NoBrowser) { $demoArguments += '--no-browser' }
& $demoPython @demoArguments
if ($LASTEXITCODE -ne 0) { throw "The player exited with code $LASTEXITCODE" }
