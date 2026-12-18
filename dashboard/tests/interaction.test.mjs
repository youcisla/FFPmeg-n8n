// Interaction regressions for the editor state machines, run with: node dashboard/tests/interaction.test.mjs
// Loads the real inline script from static/index.html in a VM with a minimal DOM stub.
import fs from 'node:fs';
import vm from 'node:vm';
import assert from 'node:assert/strict';

const html = fs.readFileSync(new URL('../static/index.html', import.meta.url), 'utf8');
const script = html
  .match(/<script>([\s\S]*)<\/script>/)[1]
  .replace(/\nboot\(\);?\s*$/, '\n');

function makeNode() {
  return {
    value: '', textContent: '', className: '', disabled: false, innerText: '', dataset: {},
    rows: [], _appended: [],
    classList: { add() {}, remove() {}, contains() { return false; } },
    append(...children) { this._appended.push(...children.filter(Boolean)); },
    addEventListener() {}, querySelectorAll() { return []; },
  };
}
const nodes = new Map();
const document = {
  getElementById(id) { if (!nodes.has(id)) nodes.set(id, makeNode()); return nodes.get(id); },
  createElement(tag) { const node = makeNode(); node.tag = tag; return node; },
  querySelector() { return null; },
  querySelectorAll() { return []; },
  body: { innerText: '' },
};
const pending = [];
const calls = [];
const posts = [];
const alerts = [];
const fetch = (url, options = {}) => {
  calls.push(String(url));
  if (options.body) posts.push({ url: String(url), body: String(options.body) });
  return new Promise((resolve) => pending.push({ url: String(url), resolve }));
};
const context = vm.createContext({
  document, fetch,
  alert: (message) => alerts.push(message),
  confirm: () => true,
  window: { alert: (message) => alerts.push(message) },
  console, setTimeout, clearTimeout, JSON, Number, Object, Set, Math, String,
  encodeURIComponent, Promise, Array,
});
vm.runInContext(script, context);
const run = (code) => vm.runInContext(code, context);
const tick = () => new Promise((resolve) => setTimeout(resolve, 0));
const respond = (index, body) =>
  pending[index].resolve({ ok: true, text: async () => JSON.stringify(body) });

// 1. Switching series is refused while a save is in flight (round-5 P1).
run("S.current='A'; S.model={segments:[{shot_id:'s01'}],title:'A'}; S.dirty=false; S.saving=true; loadSeries('B');");
await tick();
assert.equal(calls.length, 0, 'no series fetch while saving');
assert.equal(document.getElementById('series-select').value, 'A');
assert.match(alerts.join(' '), /save is in progress/);

// 2. A pending load must not overwrite edits made after it started (round-5 P2).
run("S.saving=false; S.current='A'; S.model={segments:[],title:'A',run_id:'ra'}; S.revision=10; S.plan={}; loadSeries('B');");
await tick();
assert.equal(pending.length, 1, 'load request issued');
run('S.revision += 1');
respond(0, { series: { segments: [], title: 'B', run_id: 'rb' }, script: '', review: '', script_sha256: 'x' });
await tick();
await tick();
assert.equal(run('S.current'), 'A');
assert.equal(run('S.model.title'), 'A');
assert.equal(document.getElementById('series-select').value, 'A');
assert.match(document.getElementById('editor-status').textContent, /edits kept/);

// 3. A clean pending load applies normally.
run("S.current='A'; S.model={segments:[],title:'A'}; S.revision=20; S.plan={}; loadSeries('B');");
await tick();
respond(1, { series: { segments: [], title: 'B', run_id: 'rb' }, script: '', review: '', script_sha256: 'y' });
await tick();
await tick();
assert.equal(run('S.current'), 'B');
assert.equal(run('S.model.title'), 'B');

// 4. A load that started before Save must not apply during the save (round-6 P1).
run("S.saving=false; S.current='A'; S.model={segments:[],title:'A',run_id:'ra',budget_usd:20}; S.dirty=true; S.revision=30; loadSeries('B');");
await tick();
const loadIndex = pending.length - 1;
const savePromise = run('save()');
await tick();
const saveIndex = pending.length - 1;
respond(loadIndex, { series: { segments: [], title: 'OLD A', run_id: 'ra' }, script: '', review: '', script_sha256: 'z' });
await tick();
respond(saveIndex, { ok: true, path: 'x', validation: { ok: true } });
await tick();
respond(pending.length - 1, { series: [], pipeline: [], plans: [], duration_table: [] });
await savePromise;
await tick();
assert.notEqual(run('S.model.title'), 'OLD A', 'save must not be overwritten by a pre-save load');
assert.equal(run('S.current'), 'A');

// 5. Save before the first load cannot wedge the editor (round-7 P2).
const callsBefore = calls.length;
run("S.model=null; S.saving=false; S.current=null; document.getElementById('series-select').disabled=false; save();");
await tick();
assert.equal(run('S.saving'), false);
assert.equal(document.getElementById('series-select').disabled, false);
assert.equal(calls.length, callsBefore, 'no request without a model');

// 6. A successful save with newer edits still invalidates the cached plan (round-7 P2).
run("S.model={segments:[],title:'A',run_id:'ra',budget_usd:20}; S.current='A'; S.saving=false; S.dirty=true; S.revision=40; S.plan={segments:6}; save();");
await tick();
const mismatchSave = pending.length - 1;
run('S.revision += 1');
respond(mismatchSave, { ok: true, path: 'x', validation: { ok: true } });
await tick();
await tick();
assert.equal(run('S.plan'), null, 'plan cache invalidated on write');
assert.match(document.getElementById('plan-status').textContent, /replan/);
assert.match(document.getElementById('editor-status').textContent, /saved earlier version/);
assert.equal(run('S.dirty'), true);

// 7. The resume/check target survives editor redraws (round-8 P2).
run("S.current='B'; S.model={segments:[],run_id:'new-run',title:'B'}; document.getElementById('target-run').value='old-run'; renderEditor();");
assert.equal(document.getElementById('target-run').value, 'old-run');

// 8. A successful write invalidates a plan already in flight (round-8 P2).
run("S.current='C'; S.model={segments:[],run_id:'rc',title:'C',budget_usd:20}; S.dirty=false; S.plan=null; S.planToken=0; plan();");
await tick();
const planIndex = pending.length - 1;
run('clearPlan()');
respond(planIndex, { exit_code: 0, plan: { segments: 6, total_usd: 3.14, within_budget: true }, stdout: null, stderr: '' });
await tick();
await tick();
assert.equal(run('S.plan'), null, 'stale plan response discarded');

// 9. Validation results are bound to the submitted revision (round-8 P2).
run("S.current='C'; S.model={segments:[],budget_usd:20}; S.revision=50; document.getElementById('editor-status').textContent='unchanged'; validate();");
await tick();
const validateIndex = pending.length - 1;
run('S.revision += 1');
respond(validateIndex, { ok: true, segments: 0, errors: [] });
await tick();
await tick();
assert.equal(document.getElementById('editor-status').textContent, 'unchanged');

// 10. A failed preflight clears the stale green result (round-12 P2).
run("S.preflight={ok:true,failed:[],checks:[{id:'disk',ok:true,required:'>= 2 GiB',actual:99,message:'',fix:''}]}; renderChecks();");
assert.equal(document.getElementById('preflight-status').className, 'badge local');
run("S.current='C'; preflight()");
await tick();
const preflightIndex = pending.length - 1;
pending[preflightIndex].resolve({ ok: false, text: async () => '{"error":"probe timed out"}' });
await tick();
await tick();
assert.equal(run('S.preflight'), null);
assert.notEqual(document.getElementById('preflight-status').className, 'badge local');

// 10b. The checks table shows the CLI's own verdicts, not re-derived math.
run("S.preflight={ok:false,failed:['elevenlabs:tier'],checks:[{id:'elevenlabs:tier',ok:false,required:'a paid plan',actual:'free',message:'upgrade',fix:'upgrade ElevenLabs'}]}; renderChecks();");
assert.equal(document.getElementById('preflight-status').textContent, '1 blocker');
assert.equal(document.getElementById('preflight-status').className, 'badge bad');

// 11. A failed re-plan clears the cached plan (round-13 P2).
run("S.current='C'; S.model={segments:[],run_id:'rc',title:'C',budget_usd:20}; S.dirty=false; S.plan={segments:6}; plan();");
await tick();
const failedPlan = pending.length - 1;
pending[failedPlan].resolve({ ok: false, text: async () => '{"error":"plan timeout"}' });
await tick();
await tick();
assert.equal(run('S.plan'), null);
assert.match(document.getElementById('plan-status').textContent, /error/);
assert.equal(document.getElementById('plan-budget').textContent, '-');

// 12. A stale plan failure cannot clear another series' valid plan (round-14 P2).
run("S.current='C'; S.model={segments:[],run_id:'rc',title:'C',budget_usd:20}; S.dirty=false; S.plan={segments:2}; S.planToken=0; plan();");
await tick();
const stalePlan = pending.length - 1;
run("S.planToken += 1; S.current='D'; S.plan={segments:2};");
pending[stalePlan].resolve({ ok: false, text: async () => '{"error":"old series failure"}' });
await tick();
await tick();
assert.equal(JSON.stringify(run('S.plan')), '{"segments":2}');
assert.doesNotMatch(document.getElementById('plan-status').textContent, /old series failure/);

// 13. A CLI plan failure keeps its diagnostic output (round-14 P2).
run("S.current='C'; S.model={segments:[],run_id:'rc',title:'C',budget_usd:20}; S.dirty=false; S.plan=null; S.planToken=0; plan();");
await tick();
const failedCli = pending.length - 1;
respond(failedCli, { exit_code: 1, plan: null, stdout: '', stderr: 'segments must contain exactly 32 entries' });
await tick();
await tick();
assert.equal(run('S.plan'), null);
assert.match(document.getElementById('plan-status').textContent, /plan failed \(exit 1\)/);
assert.match(document.getElementById('plan-raw').textContent, /segments must contain/);

// 14. Save cancels a pending series load and restores the selector (round-17 P2).
run("S.current='A'; S.model={segments:[],title:'A',run_id:'ra',budget_usd:20}; S.dirty=false; S.revision=60; loadSeries('B');");
await tick();
const pendingLoad = pending.length - 1;
run('save();');
await tick();
run('save();'); // second save is refused while the first is in flight
const saveRequest = pending.length - 1;
respond(pendingLoad, { series: { segments: [], title: 'B', run_id: 'rb' }, script: '', review: '', script_sha256: 'q' });
await tick();
respond(saveRequest, { ok: true, path: 'x', validation: { ok: true } });
await tick();
respond(pending.length - 1, { series: [], pipeline: [], plans: [], duration_table: [] });
await tick();
await tick();
assert.equal(run('S.current'), 'A');
assert.equal(document.getElementById('series-select').value, 'A');

// 15. A failed series load restores the active selection (round-18 P2).
run("S.current='A'; S.model={segments:[],title:'A',run_id:'ra'}; S.dirty=false; loadSeries('B');");
await tick();
const failedLoad = pending.length - 1;
pending[failedLoad].resolve({ ok: false, text: async () => '{"error":"network down"}' });
await tick();
await tick();
assert.equal(run('S.current'), 'A');
assert.equal(document.getElementById('series-select').value, 'A');
assert.match(document.getElementById('status-line').textContent, /load failed/);

// 16. Run actions are blocked while the selected series is still loading (round-19 P2).
run("S.current='A'; S.model={segments:[],title:'A',run_id:'ra',budget_usd:20}; S.dirty=false; S.plan=null; loadSeries('B');");
await tick();
document.getElementById('run-budget').value = '4';
const runCallsBefore = calls.filter((url) => url.includes('/api/run')).length;
await run("startRun('render')");
assert.equal(calls.filter((url) => url.includes('/api/run')).length, runCallsBefore);
const blockedLoad = pending.length - 1;
respond(blockedLoad, { series: { segments: [], title: 'B', run_id: 'rb' }, script: '', review: '', script_sha256: 'w' });
await tick();
await tick();
assert.equal(run('S.current'), 'B');

// 17. Render is refused without a dry-run plan for the selected provider (F5).
run("S.pendingSeries=null; S.current='C'; S.model={segments:[],run_id:'rc',title:'C',budget_usd:20}; S.dirty=false; S.plan=null; S.planProvider=null; document.getElementById('series-select').value='C'; document.getElementById('run-budget').value='4';");
const runCalls = calls.filter((url) => url.includes('/api/run')).length;
await run("startRun('render')");
assert.equal(calls.filter((url) => url.includes('/api/run')).length, runCalls);
assert.match(alerts.join(' '), /dry-run plan/);

// 18. The effective cap shown is min(typed, series budget) (F5).
run("S.model={segments:[],budget_usd:2}; document.getElementById('run-budget').value='5'; renderEffectiveCap();");
assert.match(document.getElementById('effective-cap').textContent, /\$2\.00/);
run("document.getElementById('run-budget').value=''; renderEffectiveCap();");
assert.equal(document.getElementById('effective-cap').textContent, '-');

// 19. The ledger renders unknown entries first with their reconcile command (F8/F16).
run("S.current='C'; renderLedger({entries:[{key:'k-ok',stage:'kie',state:'committed',usd:0.36},{key:'k-unk',stage:'tts',state:'unknown',usd:0.2}]}, 'run-1');");
const ledgerRows = document.getElementById('ledger-table')._appended;
assert.equal(ledgerRows.length, 2);
assert.equal(ledgerRows[0].className, 'unknown', 'unknown entries sort first');
const cells = ledgerRows[0]._appended.map((cell) => cell.textContent);
assert.equal(cells[0], 'k-unk');
assert.match(cells[4], /reconcile --run runs\/C\/run-1 --key k-unk/);

// 20. v2 shots render approval state and never show an unapproved shot as approved.
run("S.v2={shots:[{ordinal:1,shot_id:'s01',frames:96,attempts:[{attempt:1}],approved:false,problems:['not approved']}],all_shots_approved:false,final_problems:['final video missing']}; renderV2();");
let v2Rows = document.getElementById('v2-shots')._appended;
assert.equal(v2Rows.length, 1);
assert.match(document.getElementById('v2-status').textContent, /review needed/);
assert.match(v2Rows[0]._appended[4]._appended[0].textContent, /not approved/);
run("S.v2={shots:[{ordinal:1,shot_id:'s01',frames:96,attempts:[],approved:true,problems:[]}],all_shots_approved:true,final_problems:[]}; renderV2();");
v2Rows = document.getElementById('v2-shots')._appended;
assert.match(document.getElementById('v2-status').textContent, /all approved/);
assert.match(v2Rows[v2Rows.length - 1]._appended[4]._appended[0].className, /ok/);

// 21. Loading shots binds the timeline request to the selected series and run.
run("S.current='C'; S.model={run_id:'run-9'}; document.getElementById('target-run').value=''; S.v2=null; loadV2();");
await tick();
const timelineIndex = pending.length - 1;
assert.match(calls[timelineIndex], /\/api\/v2\/timeline\?id=C&run=run-9/);
respond(timelineIndex, { shots: [], all_shots_approved: false, final_problems: ['final video missing'] });
await tick();
await tick();
assert.ok(run('S.v2'), 'timeline applied');

// 22. An action is a POST to the CLI-backed verb, then a timeline reload.
run("v2Action('approve-shot',{shot:'s01',reviewer:'me',verdict:'APPROVED'});");
await tick();
const actionIndex = pending.length - 1;
assert.equal(calls[actionIndex], '/api/v2/action');
const actionBody = JSON.parse(posts[posts.length - 1].body);
assert.equal(actionBody.verb, 'approve-shot');
assert.equal(actionBody.id, 'C');
assert.equal(actionBody.run, 'run-9');
assert.equal(actionBody.verdict, 'APPROVED');
respond(actionIndex, { ok: true });
await tick();
assert.match(calls[pending.length - 1], /\/api\/v2\/timeline/);

// 23. A promotion carries the candidate path and numeric per-shot budget.
run("S.current='C'; S.model={run_id:'run-9'}; document.getElementById('target-run').value=''; document.getElementById('v2-clip').value='C:/tmp/clip.mp4'; document.getElementById('v2-usd').value='0.36'; document.getElementById('v2-cap').value='1'; v2Action('promote',{shot:'s01',clip:document.getElementById('v2-clip').value,usd:Number(document.getElementById('v2-usd').value),cap:Number(document.getElementById('v2-cap').value)});");
await tick();
const promoteBody = JSON.parse(posts[posts.length - 1].body);
assert.equal(promoteBody.verb, 'promote');
assert.equal(promoteBody.clip, 'C:/tmp/clip.mp4');
assert.equal(promoteBody.usd, 0.36);
assert.equal(promoteBody.cap, 1);

const textOf = (node) => {
  let out = String(node.textContent || '');
  for (const child of node._appended || []) out += ' ' + textOf(child);
  return out;
};
const hasTag = (node, tag) => {
  if (node.tag === tag) return true;
  return (node._appended || []).some((child) => hasTag(child, tag));
};
const loadRunFixture = async (stateResponse, assemblyResponse = { assembly: null, provenance: null }) => {
  const body = document.getElementById('run-state');
  body.textContent = '';
  body._appended = [];
  const base = pending.length;
  run("S.current='C'; S.model={run_id:'run-9'}; document.getElementById('target-run').value=''; loadRun();");
  await tick();
  assert.ok(pending.length >= base + 2, 'run-state and assembly requests issued');
  respond(base, stateResponse);
  respond(base + 1, assemblyResponse);
  await tick();
  await tick();
  return body;
};

// 24. Stale or missing report displays unknown and renders payloads as text only.
{
  const body = await loadRunFixture({
    id: 'C', run: 'run-9',
    report: { status: 'stale', last_update: null, remedy: '<img src=x onerror=alert(1)>' },
    progress: { rendered_count: 99, accepted_count: 98 },
    shots: [{ shot_id: '../escape', start_frame: 0, end_frame: 48, state: 'cached',
              last_update: null, remedy: '<script>alert(1)</script>' }],
  });
  const text = textOf(body);
  assert.match(document.getElementById('run-state-status').textContent, /run run-9/);
  assert.ok(text.includes('stale'), 'stale report state shown');
  assert.ok(!text.includes(' 99 ') && !text.includes(' 98 '), 'stale counts not shown as success');
  assert.match(text, /Rendered count\s+unknown/);
  assert.match(text, /Accepted count\s+unknown/);
  assert.ok(text.includes('../escape'), 'traversal text shown as literal text');
  assert.ok(text.includes('updated unknown'), 'missing timestamp renders unknown');
  assert.ok(text.includes('<script>alert(1)</script>'), 'HTML payload rendered as text');
  assert.ok(!hasTag(body, 'button'), 'no spend/publish/retry button rendered');
}

// 25. Current report exposes separate rendered and accepted counts from the fixture.
{
  const body = await loadRunFixture({
    id: 'C', run: 'run-9',
    report: { status: 'current', last_update: '2026-12-18T12:00:00Z', remedy: '' },
    progress: { rendered_count: 2, accepted_count: 1 },
    shots: [
      { shot_id: 'k01', start_frame: 0, end_frame: 48, state: 'cached',
        last_update: '2026-12-18T11:59:00Z', remedy: '' },
      { shot_id: 'k02', start_frame: 48, end_frame: 96, state: 'reviewed',
        last_update: '2026-12-18T12:00:00Z', remedy: 'accepted by Q' },
    ],
  });
  const text = textOf(body);
  assert.match(text, /Rendered count\s+2/);
  assert.match(text, /Accepted count\s+1/);
  assert.match(text, /k01\s+0- 48 \| cached/);
  assert.match(text, /k02\s+48- 96 \| reviewed/);
  assert.ok(text.includes('updated 2026-12-18T11:59:00Z'));
  assert.ok(text.includes('accepted by Q'));
}

// 26. Projection is removed when the response drifts to another id or run.
{
  const body = await loadRunFixture({
    id: 'OTHER', run: 'run-9',
    report: { status: 'current' }, progress: { rendered_count: 1, accepted_count: 1 },
    shots: [{ shot_id: 'k01', start_frame: 0, end_frame: 48, state: 'reviewed' }],
  });
  assert.match(document.getElementById('run-state-status').textContent, /drift/);
  assert.equal(textOf(body).trim(), '');
}

// 27. Hidden document schedules no extra polling.
{
  document.hidden = true;
  run("S.job='job-1'; S.jobToken=7; S.offset=0; if (S.pollTimer) clearTimeout(S.pollTimer); S.pollTimer=null; pollJob();");
  await tick();
  const jobIndex = pending.length - 1;
  respond(jobIndex, { status: 'running', log: '', next: 1 });
  await tick();
  assert.equal(run('S.pollTimer'), null);
  document.hidden = false;
}

// 28. Layout and accessibility guards for narrow screens and keyboard focus.
assert.ok(html.includes('name="viewport"'));
assert.ok(html.includes(':focus-visible'));
assert.ok(html.includes('.card{overflow-x:auto}'));
assert.ok(html.includes('table{width:100%;max-width:100%'));
assert.ok(html.includes('overflow-wrap:anywhere'));
assert.ok(html.includes('box-sizing:border-box'));
const buttons = [...html.matchAll(/<button\b[^>]*>([\s\S]*?)<\/button>/g)];
for (const match of buttons) {
  const label = match[1].replace(/<[^>]+>/g, '').trim();
  assert.ok(label.length > 0 || /aria-label=/.test(match[0]), 'button needs an accessible label');
}
assert.ok(!/min-width:\s*(?:3[89]\d|[4-9]\d\d)px/.test(html), 'no fixed width above 375px');

console.log('interaction tests: 28 passed');
