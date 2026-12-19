# Fill the values below. See HUONG-DAN-SU-DUNG.md
$PROJECT = ''
$AGENTS = ''
$MODE = ''

$ErrorActionPreference = 'Stop'
if ($args.Count) { throw 'Edit the settings above and run without arguments.' }
$scriptPath = Join-Path $PSScriptRoot 'tools/project.py'
$settings = @("PROJECT=$PROJECT", "AGENTS=$AGENTS", "MODE=$MODE")
if (Get-Command py.exe -ErrorAction SilentlyContinue) {
    & py.exe -3 $scriptPath configured-update @settings
} else {
    & python.exe $scriptPath configured-update @settings
}
exit $LASTEXITCODE
