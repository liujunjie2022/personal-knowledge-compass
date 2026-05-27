$ErrorActionPreference = "Stop"

$repoRoot = Split-Path -Parent $PSScriptRoot
$script = Join-Path $repoRoot "skill\personal-knowledge-compass\scripts\inventory_files.py"
$sample = Join-Path $repoRoot "examples\sample-workspace"

python $script $sample --format markdown
