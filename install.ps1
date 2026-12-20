# Fill the values below. See HUONG-DAN-SU-DUNG.md
$PROJECT = ''
$AGENTS = ''
$SKILL_GROUPS = ''
$DEV = ''
$ROUTING = ''
$MEMORY = ''
$CONTEXT = ''
$RECONFIGURE = ''
$MODE = ''

$ErrorActionPreference = 'Stop'
if ($args.Count) { throw 'Edit the settings above and run without arguments.' }
$scriptPath = Join-Path $PSScriptRoot 'tools/project.py'
$settings = @("PROJECT=$PROJECT", "AGENTS=$AGENTS", "SKILL_GROUPS=$SKILL_GROUPS", "DEV=$DEV", "ROUTING=$ROUTING", "MEMORY=$MEMORY", "CONTEXT=$CONTEXT", "RECONFIGURE=$RECONFIGURE", "MODE=$MODE")
if (Get-Command py.exe -ErrorAction SilentlyContinue) {
    & py.exe -3 $scriptPath configured-install @settings
} else {
    & python.exe $scriptPath configured-install @settings
}
exit $LASTEXITCODE
