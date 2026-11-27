import fs from 'node:fs';

const EXPECTED = { id: 'IDEy6eNDba5io6E1', name: 'imagevideo2026' };
const [mode, a, b] = process.argv.slice(2);
const read = (p) => JSON.parse(fs.readFileSync(p, 'utf8'));
const write = (p, o) => fs.writeFileSync(p, JSON.stringify(o, null, 2) + '\n');
const unwrap = (raw) => (Array.isArray(raw) ? raw[0] : raw);
const stable = (v) => (v === null || typeof v !== 'object' ? JSON.stringify(v)
  : Array.isArray(v) ? '[' + v.map(stable).join(',') + ']'
  : '{' + Object.keys(v).sort().map((k) => JSON.stringify(k) + ':' + stable(v[k])).join(',') + '}');

function validate(w) {
  if (!w || w.id !== EXPECTED.id || w.name !== EXPECTED.name) throw new Error('unexpected workflow ' + w?.id + ' / ' + w?.name);
  if (w.shared?.[0]?.workflowId !== w.id) throw new Error('shared.workflowId mismatch');
  if (!w.versionId) throw new Error('missing versionId');
  if (!Array.isArray(w.nodes) || !w.connections) throw new Error('malformed workflow');
  return w;
}

if (mode === 'normalize') {
  const raw = read(a);
  const list = Array.isArray(raw) ? raw : [raw];
  if (list.length !== 1) throw new Error('expected exactly one workflow, got ' + list.length);
  const w = validate(list[0]);
  write(b, w);
  console.log(w.id, w.name, 'nodes', w.nodes.length, 'version', w.versionId);
} else if (mode === 'wrap') {
  const w = validate(read(a));
  write(b, [w]);
} else if (mode === 'compare') {
  const srv = validate(unwrap(read(a)));
  const loc = validate(unwrap(read(b)));
  const sig = (n) => stable({
    type: n.type,
    typeVersion: n.typeVersion,
    parameters: n.parameters,
    credentials: n.credentials,
    onError: n.onError,
    retryOnFail: n.retryOnFail,
    maxTries: n.maxTries,
    waitBetweenTries: n.waitBetweenTries,
    disabled: n.disabled,
    webhookId: n.webhookId,
    alwaysOutputData: n.alwaysOutputData,
    executeOnce: n.executeOnce,
    continueOnFail: n.continueOnFail,
  });
  const s = new Map(srv.nodes.map((n) => [n.name, n]));
  const l = new Map(loc.nodes.map((n) => [n.name, n]));
  const onlyServer = [...s.keys()].filter((k) => !l.has(k));
  const onlyLocal = [...l.keys()].filter((k) => !s.has(k));
  const changed = [...s.keys()].filter((k) => l.has(k) && sig(s.get(k)) !== sig(l.get(k)));
  const connectionsEqual = stable(srv.connections) === stable(loc.connections);
  const wf = (x) => stable({ settings: x.settings, active: x.active, name: x.name });
  const workflowEqual = wf(srv) === wf(loc);
  console.log(JSON.stringify({ onlyServer, onlyLocal, changed, connectionsEqual, workflowEqual }, null, 2));
  if (onlyServer.length || onlyLocal.length || changed.length || !connectionsEqual || !workflowEqual) process.exitCode = 1;
} else {
  throw new Error('mode must be normalize, wrap or compare');
}
