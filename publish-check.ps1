$ErrorActionPreference = 'Stop'

$required = @(
  'gh_log_parser.py',
  'README.md',
  'tests\test_parser.py',
  'sample-failed-job.log',
  'sample-output.json',
  '.github\workflows\ci.yml'
)

foreach ($path in $required) {
  if (-not (Test-Path -LiteralPath (Join-Path $PSScriptRoot $path))) {
    throw "Missing release file: $path"
  }
}

$status = git -C $PSScriptRoot status --short
if ($status) { throw "Repository is not clean:`n$status" }

$branch = git -C $PSScriptRoot branch --show-current
$commit = git -C $PSScriptRoot rev-parse HEAD
$remotes = @(git -C $PSScriptRoot remote)
if ($remotes -notcontains 'origin') {
  Write-Output "READY_LOCAL_ONLY branch=$branch commit=$commit"
  Write-Output 'No origin is configured; no network publish or push was attempted.'
  exit 0
}

$remote = git -C $PSScriptRoot remote get-url origin

Write-Output "READY_FOR_OWNER_REVIEW branch=$branch commit=$commit remote=$remote"
Write-Output 'This check never pushes or claims a WorkProtocol job.'
