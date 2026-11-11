$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path (Split-Path $PSScriptRoot -Parent) -Parent
$runtimeRoot = Join-Path $env:USERPROFILE '.cache\codex-runtimes\codex-primary-runtime\dependencies'
$gitBin = Join-Path $runtimeRoot 'native\git\cmd\git.exe'
$pythonBin = Join-Path $runtimeRoot 'python\python.exe'
$venvPython = Join-Path $projectRoot '.venv-bto\Scripts\python.exe'
$repoPath = Join-Path $projectRoot 'external\bto'
$pinnedCommit = 'c4bcc82580861e18d08a6e3bebe893caf4c8c314'
if (-not (Test-Path -LiteralPath $repoPath)) {
    & $gitBin clone 'https://github.com/emmo-repo/application-battery-testing-ontology.git' $repoPath
    if ($LASTEXITCODE -ne 0) { throw 'Git clone failed' }
    & $gitBin -C $repoPath checkout --detach $pinnedCommit
    if ($LASTEXITCODE -ne 0) { throw 'Pinned baseline checkout failed' }
}
$actualCommit = (& $gitBin -C $repoPath rev-parse HEAD).Trim()
if ($LASTEXITCODE -ne 0 -or $actualCommit -ne $pinnedCommit) {
    throw 'Checkout does not match the pinned baseline; inspect manually before proceeding.'
}
if (-not (Test-Path -LiteralPath $venvPython)) {
    & $pythonBin -m venv (Join-Path $projectRoot '.venv-bto')
    if ($LASTEXITCODE -ne 0) { throw 'Venv creation failed' }
}
& $venvPython -m pip install -r (Join-Path $PSScriptRoot 'requirements.lock.txt')
if ($LASTEXITCODE -ne 0) { throw 'Package installation failed' }
& $venvPython -m pip check
if ($LASTEXITCODE -ne 0) { throw 'Package dependency check failed' }
