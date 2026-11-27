param([ValidateSet('pull', 'push')][string]$Mode = 'pull')
$ErrorActionPreference = 'Stop'

$root = Split-Path -Parent $PSScriptRoot
$key = Join-Path $env:USERPROFILE '.ssh\oci-n8n.key'
$target = 'opc@141.253.112.0'
$id = 'IDEy6eNDba5io6E1'
$local = Join-Path $root 'workflows\imagevideo2026.json'
$nodeScript = Join-Path $PSScriptRoot 'sync-workflow.mjs'
$remote = '/tmp/iv2026-sync.json'
$ssh = @('-i', $key, '-o', 'BatchMode=yes')

function Invoke-N8n([string]$n8nArgs) {
  & ssh @ssh $target "export PATH=/opt/node/bin:`$PATH; /opt/npm-global/bin/n8n $n8nArgs"
}

if ($Mode -eq 'pull') {
  Invoke-N8n "export:workflow --id=$id --output=$remote"
  & scp @ssh "${target}:$remote" "$env:TEMP\iv2026-sync.json"
  & node $nodeScript normalize "$env:TEMP\iv2026-sync.json" $local
} else {
  $timer = & ssh @ssh $target 'systemctl is-active n8n-sync.timer'
  if ($timer -eq 'active') { throw 'n8n-sync.timer is active; stop it before pushing' }
  & node $nodeScript wrap $local "$env:TEMP\iv2026-push.json"
  & scp @ssh "$env:TEMP\iv2026-push.json" "${target}:$remote"
  Invoke-N8n "import:workflow --input=$remote"
  & scp @ssh "${target}:$remote" "$env:TEMP\iv2026-after.json"
  & node $nodeScript compare "$env:TEMP\iv2026-after.json" $local
  & node $nodeScript normalize "$env:TEMP\iv2026-after.json" $local
}
