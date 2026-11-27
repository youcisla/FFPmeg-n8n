import fs from 'node:fs';

const [mode, a, b] = process.argv.slice(2);
const read = (p) => JSON.parse(fs.readFileSync(p, 'utf8'));
const unwrap = (raw) => (Array.isArray(raw) ? raw[0] : raw);
const write = (p, o) => fs.writeFileSync(p, JSON.stringify(o, null, 2) + '\n');

if (mode === 'normalize') {
  const raw = read(a);
  const list = Array.isArray(raw) ? raw : [raw];
  if (list.length !== 1) throw new Error('expected exactly one workflow, got ' + list.length);
  const w = list[0];
  if (!w.id || !w.name) throw new Error('missing workflow id or name');
  if (w.shared?.[0]?.workflowId !== w.id) throw new Error('shared.workflowId mismatch');
  write(b, w);
  console.log(w.id, w.name, 'nodes', w.nodes.length, 'version', w.versionId);
} else if (mode === 'wrap') {
  write(b, [read(a)]);
} else if (mode === 'compare') {
  const srv = unwrap(read(a));
  const loc = unwrap(read(b));
  const s = new Map(srv.nodes.map((n) => [n.name, n]));
  const l = new Map(loc.nodes.map((n) => [n.name, n]));
  const onlyServer = [...s.keys()].filter((k) => !l.has(k));
  const onlyLocal = [...l.keys()].filter((k) => !s.has(k));
  const paramDiff = [...s.keys()].filter(
    (k) => l.has(k) && JSON.stringify(s.get(k).parameters) !== JSON.stringify(l.get(k).parameters),
  );
  const connectionsEqual = JSON.stringify(srv.connections) === JSON.stringify(loc.connections);
  console.log(JSON.stringify({ onlyServer, onlyLocal, paramDiff, connectionsEqual }, null, 2));
  if (onlyServer.length || onlyLocal.length || paramDiff.length || !connectionsEqual) process.exitCode = 1;
} else {
  throw new Error('mode must be normalize, wrap or compare');
}
