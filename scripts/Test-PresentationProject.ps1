param([Parameter(Mandatory=$true)][string]$Name)
$ErrorActionPreference = 'Stop'
if ($Name -notmatch '^[a-zA-Z0-9][a-zA-Z0-9_-]*$') { throw 'Invalid project name.' }
$project = Join-Path (Join-Path (Split-Path -Parent $PSScriptRoot) 'projects') $Name
if (-not (Test-Path -LiteralPath $project -PathType Container)) { throw "Project does not exist: $project" }
$issues = @()
foreach ($file in @('brief.md','research.md','evidence.md','assets.md','outline.md','qa.md')) {
    $path = Join-Path $project $file
    if (-not (Test-Path -LiteralPath $path -PathType Leaf)) { $issues += "Missing: $file"; continue }
    $content = Get-Content -LiteralPath $path -Raw
    if ([string]::IsNullOrWhiteSpace($content) -or $content -match '\bTODO\b') { $issues += "Incomplete: $file" }
}
if (-not (Get-ChildItem -LiteralPath (Join-Path $project 'output') -Filter '*.pptx' -File -ErrorAction SilentlyContinue)) { $issues += 'No PPTX in output' }
if ($issues.Count) { $issues | ForEach-Object { Write-Output $_ }; exit 1 }
Write-Output 'Workflow files contain no TODO markers and a PPTX exists. Manual evidence and visual checks are still required.'
