param([Parameter(Mandatory=$true)][string]$Name)
$ErrorActionPreference = 'Stop'
if ($Name -notmatch '^[a-zA-Z0-9][a-zA-Z0-9_-]*$') { throw 'Name must contain only letters, numbers, hyphens or underscores.' }
$root = Split-Path -Parent $PSScriptRoot
$project = Join-Path (Join-Path $root 'projects') $Name
if (Test-Path -LiteralPath $project) { throw "Project already exists: $project" }
New-Item -ItemType Directory -Path $project -Force | Out-Null
foreach ($dir in @('input','output','working')) { New-Item -ItemType Directory -Path (Join-Path $project $dir) | Out-Null }
Copy-Item -Path (Join-Path $root 'harness/templates/*.md') -Destination $project
Write-Output "Created $project"
