$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path (Split-Path $PSScriptRoot -Parent) -Parent
$venvPython = Join-Path $projectRoot '.venv-bto\Scripts\python.exe'
if (-not (Test-Path -LiteralPath $venvPython)) { throw 'Run Setup.ps1 first.' }
& $venvPython -X utf8 (Join-Path $PSScriptRoot 'smoke.py')
if ($LASTEXITCODE -ne 0) { throw 'BTO source/query smoke run failed; inspect the output.' }
