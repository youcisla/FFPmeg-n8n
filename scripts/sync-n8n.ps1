param([ValidateSet('pull', 'push')][string]$Mode = 'pull')
$ErrorActionPreference = 'Stop'

$root = Split-Path -Parent $PSScriptRoot
$key = Join-Path $env:USERPROFILE '.ssh\oci-n8n.key'
$target = 'opc@141.253.112.0'
$id = 'IDEy6eNDba5io6E1'
$local = Join-Path $root 'workflows\imagevideo2026.json'
$nodeScript = Join-Path $PSScriptRoot 'sync-workflow.mjs'
$ssh = @('-i', $key, '-o', 'BatchMode=yes')

function Assert-Exit([string]$what) {
  if ($LASTEXITCODE -ne 0) { throw "$what failed (exit $LASTEXITCODE)" }
}
function Invoke-N8n([string]$n8nArgs) {
  & ssh @ssh $target "export PATH=/opt/node/bin:`$PATH; /opt/npm-global/bin/n8n $n8nArgs"
  Assert-Exit "n8n $n8nArgs"
}

$remoteDir = (& ssh @ssh $target 'mktemp -d /tmp/n8n-sync.XXXXXX').Trim()
Assert-Exit 'mktemp'
if ($remoteDir -notmatch '^/tmp/n8n-sync\.[A-Za-z0-9]+$') { throw "unexpected remote dir: $remoteDir" }
& ssh @ssh $target "chmod 700 $remoteDir"; Assert-Exit 'chmod'
$remoteImport = "$remoteDir/import.json"
$remoteExport = "$remoteDir/export.json"

try {
  if ($Mode -eq 'pull') {
    Invoke-N8n "export:workflow --id=$id --output=$remoteExport"
    & scp @ssh "${target}:$remoteExport" "$env:TEMP\iv2026-sync.json"; Assert-Exit 'scp pull'
    & node $nodeScript normalize "$env:TEMP\iv2026-sync.json" $local; Assert-Exit 'normalize'
  } else {
    $timer = (& ssh @ssh $target 'systemctl is-active n8n-sync.timer').Trim()
    $timerExit = $LASTEXITCODE
    if ($timer -eq 'active') { throw 'n8n-sync.timer is active; stop it before pushing' }
    if ($timerExit -ne 0 -and $timerExit -ne 3) { throw "timer check failed (exit $timerExit)" }

    & node $nodeScript wrap $local "$env:TEMP\iv2026-push.json"; Assert-Exit 'wrap'
    & scp @ssh "$env:TEMP\iv2026-push.json" "${target}:$remoteImport"; Assert-Exit 'scp push'
    Invoke-N8n "import:workflow --input=$remoteImport"
    Invoke-N8n "export:workflow --id=$id --output=$remoteExport"
    & scp @ssh "${target}:$remoteExport" "$env:TEMP\iv2026-after.json"; Assert-Exit 'scp export'
    & node $nodeScript compare "$env:TEMP\iv2026-after.json" $local; Assert-Exit 'compare (diff found)'
    & node $nodeScript normalize "$env:TEMP\iv2026-after.json" $local; Assert-Exit 'normalize'
  }
} finally {
  & ssh @ssh $target "rm -rf $remoteDir" | Out-Null
}
