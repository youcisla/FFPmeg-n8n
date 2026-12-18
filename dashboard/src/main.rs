//! Local pipeline cockpit: a thin, localhost-only view over the Python video pipeline.
//!
//! The Python CLI remains the source of truth. This server reads its JSON artifacts,
//! forwards plan/run/validate calls to the same code paths, and never recomputes cost
//! or validation. See docs/DASHBOARD-ADR.md.

use axum::{
    extract::{Query, Request, State},
    http::{header, HeaderMap, Method, StatusCode},
    middleware::{self, Next},
    response::{Html, IntoResponse, Response},
    routing::{get, post},
    Json, Router,
};
use serde::Serialize;
use serde_json::{json, Value};
use std::{
    collections::HashMap,
    fs,
    io::{BufRead, BufReader, Read},
    path::{Component, Path, PathBuf},
    process::{Command, Stdio},
    sync::{Arc, Mutex},
    time::{Duration, SystemTime, UNIX_EPOCH},
};

const INDEX: &str = include_str!("../static/index.html");
const CAPTION_LIMIT: u64 = 1_048_576;
const DOC_ALLOWLIST: &[&str] = &[
    "PLAN-8MIN.md",
    "PLAN-SHORT.md",
    "docs/PIPELINE-WORKFLOW.md",
    "docs/SHORT-PIPELINE-DASHBOARD-BRIEF.md",
    "docs/SHORT-FORMAT-PROPOSAL.md",
    "docs/DASHBOARD-ADR.md",
];

#[derive(Clone, Serialize)]
struct Job {
    status: String,
    exit_code: Option<i64>,
    log: String,
    pid: Option<u32>,
}

struct AppState {
    root: PathBuf,
    port: u16,
    secrets: Vec<String>,
    jobs: Arc<Mutex<HashMap<String, Job>>>,
}

type ApiResult = Result<Json<Value>, (StatusCode, String)>;

fn bad(message: impl Into<String>) -> (StatusCode, String) {
    (StatusCode::BAD_REQUEST, message.into())
}

fn server_error(message: impl std::fmt::Display) -> (StatusCode, String) {
    (StatusCode::INTERNAL_SERVER_ERROR, message.to_string())
}

fn safe_slug(value: &str) -> bool {
    const RESERVED: [&str; 22] = [
        "CON", "PRN", "AUX", "NUL", "COM1", "COM2", "COM3", "COM4", "COM5", "COM6", "COM7", "COM8",
        "COM9", "LPT1", "LPT2", "LPT3", "LPT4", "LPT5", "LPT6", "LPT7", "LPT8", "LPT9",
    ];
    let mut chars = value.chars();
    let stem = value.split('.').next().unwrap_or("").to_ascii_uppercase();
    !RESERVED.contains(&stem.as_str())
        && matches!(chars.next(), Some(c) if c.is_ascii_alphanumeric())
        && value.len() <= 64
        && value
            .chars()
            .all(|c| c.is_ascii_alphanumeric() || c == '.' || c == '_' || c == '-')
}

/// The only accepted run path shape under the pipeline directory:
/// runs/<series>/<run>, all normal components.
fn safe_run_path(pipeline_root: &Path, out: &str, slug: &str) -> Result<PathBuf, String> {
    let path = Path::new(out);
    if path.is_absolute() {
        return Err("run path must be relative".into());
    }
    let mut parts = Vec::new();
    for component in path.components() {
        match component {
            Component::Normal(value) => parts.push(value.to_string_lossy().to_string()),
            _ => return Err("run path must not contain . or ..".into()),
        }
    }
    if parts.len() != 3
        || parts[0] != "runs"
        || parts[1] != slug
        || !safe_slug(&parts[1])
        || !safe_slug(&parts[2])
    {
        return Err(format!("run path must be runs/{slug}/<run>"));
    }
    Ok(pipeline_root.join(path))
}

/// Verbs the dashboard may forward to v2_cli.py; anything else is refused.
const V2_VERBS: &[&str] = &[
    "timeline",
    "approve-shot",
    "promote",
    "assemble",
    "check",
    "approve-final",
    "media-gate",
];

/// Resolve a relative artifact path inside a run directory; traversal is refused.
fn safe_run_file(run_dir: &Path, relative: &str) -> Result<PathBuf, String> {
    let path = Path::new(relative);
    if path.is_absolute() {
        return Err("artifact path must be relative".into());
    }
    for component in path.components() {
        match component {
            Component::Normal(_) => {}
            _ => return Err("artifact path must not contain . or ..".into()),
        }
    }
    Ok(run_dir.join(path))
}

fn v2_args(verb: &str, run_dir: &Path, ir: &Path, body: &Value) -> Result<Vec<String>, String> {
    if !V2_VERBS.contains(&verb) {
        return Err(format!("verb is not allowlisted: {verb}"));
    }
    let mut args = vec![
        "v2_cli.py".to_string(),
        verb.to_string(),
        "--run".to_string(),
        run_dir.to_string_lossy().to_string(),
    ];
    if verb != "approve-final" {
        args.push("--ir".to_string());
        args.push(ir.to_string_lossy().to_string());
    }
    let text = |key: &str| -> Result<String, String> {
        body.get(key)
            .and_then(|value| value.as_str())
            .map(|value| value.to_string())
            .ok_or_else(|| format!("{key} is required"))
    };
    match verb {
        "approve-shot" => {
            args.extend(["--shot".into(), text("shot")?]);
            args.extend(["--reviewer".into(), text("reviewer")?]);
            args.extend(["--verdict".into(), text("verdict")?]);
            if let Some(note) = body.get("note").and_then(|value| value.as_str()) {
                args.extend(["--note".into(), note.to_string()]);
            }
        }
        "promote" => {
            args.extend(["--shot".into(), text("shot")?]);
            args.extend(["--clip".into(), text("clip")?]);
            for key in ["usd", "cap"] {
                let value = body
                    .get(key)
                    .and_then(|value| value.as_f64())
                    .ok_or_else(|| format!("{key} is required"))?;
                args.extend([format!("--{key}"), value.to_string()]);
            }
        }
        "approve-final" => {
            args.extend(["--file".into(), text("file")?]);
            args.extend(["--reviewer".into(), text("reviewer")?]);
        }
        "media-gate" => args.extend(["--file".into(), text("file")?]),
        _ => {}
    }
    Ok(args)
}

fn duration_seconds(segments: u64) -> f64 {
    (96 + 360 * segments) as f64 / 24.0
}

fn duration_table() -> Vec<Value> {
    [1, 6, 12, 32]
        .iter()
        .map(|n| json!({"segments": n, "seconds": duration_seconds(*n)}))
        .collect()
}

fn pipeline_dir(root: &Path) -> PathBuf {
    root.join("pipelines").join("blender_kie")
}

fn python_command() -> Command {
    let mut command =
        Command::new(std::env::var("COCKPIT_PYTHON").unwrap_or_else(|_| "python".to_string()));
    command
        .env("PYTHONIOENCODING", "utf-8")
        .env("PYTHONUTF8", "1");
    command
}

fn require_cockpit(headers: &HeaderMap) -> Result<(), (StatusCode, String)> {
    let ok = headers
        .get("x-cockpit")
        .and_then(|value| value.to_str().ok())
        == Some("1");
    if ok {
        Ok(())
    } else {
        Err((
            StatusCode::FORBIDDEN,
            "missing X-Cockpit: 1 header".to_string(),
        ))
    }
}

/// Browser DNS-rebinding defence: the Host header must name this loopback server.
fn trusted_host(host: &str, port: u16) -> bool {
    let allowed = [
        format!("127.0.0.1:{port}"),
        format!("localhost:{port}"),
        format!("[::1]:{port}"),
    ];
    allowed.iter().any(|value| value == host)
        || (port == 80 && ["127.0.0.1", "localhost", "[::1]"].contains(&host))
}

/// A present Origin must be this server's http origin; absent Origin (CLI clients) is allowed.
fn trusted_origin(origin: &str, port: u16) -> bool {
    origin
        .strip_prefix("http://")
        .map(|host| trusted_host(host, port))
        .unwrap_or(false)
}

async fn guard_requests(
    State(state): State<Arc<AppState>>,
    request: Request,
    next: Next,
) -> Response {
    let host = request
        .headers()
        .get(header::HOST)
        .and_then(|value| value.to_str().ok())
        .map(str::to_string);
    if !host
        .as_deref()
        .map(|value| trusted_host(value, state.port))
        .unwrap_or(false)
    {
        return (StatusCode::FORBIDDEN, "untrusted Host header").into_response();
    }
    // A cross-site page can trigger GET side effects (preflight calls providers),
    // so refuse any browser-flagged cross-site request, whatever the method.
    if let Some(site) = request
        .headers()
        .get("sec-fetch-site")
        .and_then(|value| value.to_str().ok())
    {
        if site != "same-origin" && site != "none" {
            return (StatusCode::FORBIDDEN, "cross-site request refused").into_response();
        }
    }
    if request.method() == Method::POST {
        let origin = request
            .headers()
            .get(header::ORIGIN)
            .and_then(|value| value.to_str().ok())
            .map(str::to_string);
        if let Some(origin) = origin {
            if !trusted_origin(&origin, state.port) {
                return (StatusCode::FORBIDDEN, "untrusted Origin header").into_response();
            }
        }
    }
    next.run(request).await
}

/// Strip voice IDs from any `text-to-speech/<id>` URL that reaches a client.
fn redact_voice_urls(text: &str) -> String {
    const MARKER: &str = "text-to-speech/";
    let mut out = String::new();
    let mut rest = text;
    while let Some(index) = rest.find(MARKER) {
        let (head, tail) = rest.split_at(index + MARKER.len());
        out.push_str(head);
        let end = tail
            .find(|c: char| !(c.is_ascii_alphanumeric() || c == '-' || c == '_'))
            .unwrap_or(tail.len());
        out.push_str("REDACTED");
        rest = &tail[end..];
    }
    out.push_str(rest);
    out
}

/// Read the configured credential values (never returned) so outbound text can be scrubbed.
fn load_secrets(root: &Path) -> Vec<String> {
    const NAMES: [&str; 4] = [
        "JANCTION_RENDER_API_KEY",
        "KIE_API_KEY",
        "ELEVENLABS_API_KEY",
        "ELEVENLABS_VOICE_ID",
    ];
    let mut secrets = Vec::new();
    let mut add = |value: &str| {
        let value = value
            .trim()
            .trim_matches(|c| c == '"' || c == '\'')
            .to_string();
        if value.is_empty() {
            return;
        }
        let escaped = value.replace('\n', "\\n").replace('\r', "\\r");
        let trimmed = value.trim().to_string();
        for variant in [value, escaped, trimmed] {
            if !variant.is_empty() && !secrets.contains(&variant) {
                secrets.push(variant);
            }
        }
    };
    for name in NAMES {
        if let Ok(value) = std::env::var(name) {
            add(&value);
        }
    }
    if let Ok(text) = fs::read_to_string(root.join(".env")) {
        for line in text.lines() {
            let line = line.trim();
            if line.starts_with('#') || !line.contains('=') {
                continue;
            }
            let (name, value) = line.split_once('=').unwrap_or(("", ""));
            if NAMES.contains(&name.trim()) {
                add(value);
            }
        }
    }
    secrets
}

fn redact_text(text: &str, secrets: &[String]) -> String {
    let mut out = redact_voice_urls(text);
    for secret in secrets {
        if !secret.is_empty() {
            out = out.replace(secret, "REDACTED");
        }
    }
    out
}

fn redact_value(value: &mut Value, secrets: &[String]) {
    match value {
        Value::String(text) => *text = redact_text(text, secrets),
        Value::Array(items) => items
            .iter_mut()
            .for_each(|item| redact_value(item, secrets)),
        Value::Object(map) => map
            .values_mut()
            .for_each(|item| redact_value(item, secrets)),
        _ => {}
    }
}

fn read_json(path: &Path) -> Option<Value> {
    fs::read_to_string(path)
        .ok()
        .and_then(|text| serde_json::from_str(&text).ok())
}

/// The UI never receives a voice ID value; it stays in series.json on disk.
fn redact_series(series: &Value) -> Value {
    let mut copy = series.clone();
    if let Some(voice) = copy
        .get_mut("voice")
        .and_then(|value| value.as_object_mut())
    {
        if voice.contains_key("voice_id") {
            voice.insert("voice_id".to_string(), json!("REDACTED"));
        }
    }
    copy
}

/// Saving keeps the voice binding from disk; the UI cannot change it.
fn preserve_voice(mut incoming: Value, existing: &Value) -> Value {
    if let Some(voice) = existing.get("voice").cloned() {
        if let Some(object) = incoming.as_object_mut() {
            object.insert("voice".to_string(), voice);
        }
    }
    incoming
}

fn count_artifacts(dir: &Path, prefix: &str, suffix: &str) -> usize {
    fs::read_dir(dir)
        .map(|entries| {
            entries
                .flatten()
                .filter(|entry| {
                    let name = entry.file_name();
                    let name = name.to_string_lossy();
                    name.starts_with(prefix) && name.ends_with(suffix)
                })
                .count()
        })
        .unwrap_or(0)
}

fn runs_for(root: &Path, slug: &str) -> Vec<Value> {
    let dir = root.join("pipelines/blender_kie/runs").join(slug);
    let mut runs = Vec::new();
    if let Ok(entries) = fs::read_dir(dir) {
        for entry in entries.flatten() {
            let path = entry.path();
            if !path.is_dir() {
                continue;
            }
            let Some(run_id) = path.file_name().and_then(|name| name.to_str()) else {
                continue;
            };
            if !safe_slug(run_id) {
                continue;
            }
            let record = read_json(&path.join("long-run.json"));
            runs.push(json!({
                "run_id": run_id,
                "approved": path.join("approval.json").exists(),
                "status": record.as_ref().and_then(|r| r.get("status")).cloned(),
                "final": path.join("final.mp4").exists(),
            }));
        }
    }
    runs.sort_by(|a, b| a["run_id"].as_str().cmp(&b["run_id"].as_str()));
    runs
}

fn list_series(root: &Path) -> Vec<Value> {
    let dir = root.join("pipelines/blender_kie/series");
    let mut list = Vec::new();
    if let Ok(entries) = fs::read_dir(dir) {
        for entry in entries.flatten() {
            let path = entry.path();
            if !path.is_dir() {
                continue;
            }
            let Some(slug) = path.file_name().and_then(|name| name.to_str()) else {
                continue;
            };
            if !safe_slug(slug) {
                continue;
            }
            let series = read_json(&path.join("series.json"));
            let has_review = path.join("REVIEW.md").exists();
            list.push(json!({
                "id": slug,
                "has_series": series.is_some(),
                "title": series.as_ref().and_then(|s| s.get("title")).cloned(),
                "segments": series
                    .as_ref()
                    .and_then(|s| s.get("segments"))
                    .and_then(|v| v.as_array())
                    .map(Vec::len),
                "run_id": series.as_ref().and_then(|s| s.get("run_id")).cloned(),
                "has_review": has_review,
                "runs": runs_for(root, slug),
            }));
        }
    }
    list.sort_by(|a, b| a["id"].as_str().cmp(&b["id"].as_str()));
    list
}

async fn run_cli(
    root: &Path,
    args: Vec<String>,
    timeout_secs: u64,
) -> Result<std::process::Output, String> {
    let dir = pipeline_dir(root);
    let timeout = Duration::from_secs(timeout_secs);
    tokio::task::spawn_blocking(move || run_with_timeout(dir, &args, timeout))
        .await
        .map_err(|error| error.to_string())?
}

/// Job object bound to the child: dropping it kills any surviving descendants on Windows.
#[cfg(windows)]
struct JobGuard(windows_sys::Win32::Foundation::HANDLE);

#[cfg(windows)]
impl Drop for JobGuard {
    fn drop(&mut self) {
        unsafe {
            windows_sys::Win32::Foundation::CloseHandle(self.0);
        }
    }
}

#[cfg(windows)]
fn create_kill_on_close_job(pid: u32) -> Option<JobGuard> {
    use windows_sys::Win32::Foundation::{CloseHandle, HANDLE};
    use windows_sys::Win32::System::JobObjects::{
        AssignProcessToJobObject, CreateJobObjectW, JobObjectExtendedLimitInformation,
        SetInformationJobObject, JOBOBJECT_EXTENDED_LIMIT_INFORMATION,
        JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE,
    };
    use windows_sys::Win32::System::Threading::{
        OpenProcess, PROCESS_SET_QUOTA, PROCESS_TERMINATE,
    };
    unsafe {
        let job: HANDLE = CreateJobObjectW(std::ptr::null(), std::ptr::null());
        if job.is_null() {
            return None;
        }
        let mut info: JOBOBJECT_EXTENDED_LIMIT_INFORMATION = std::mem::zeroed();
        info.BasicLimitInformation.LimitFlags = JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE;
        let configured = SetInformationJobObject(
            job,
            JobObjectExtendedLimitInformation,
            &info as *const _ as *const std::ffi::c_void,
            std::mem::size_of::<JOBOBJECT_EXTENDED_LIMIT_INFORMATION>() as u32,
        );
        if configured == 0 {
            CloseHandle(job);
            return None;
        }
        let process = OpenProcess(PROCESS_SET_QUOTA | PROCESS_TERMINATE, 0, pid);
        if process.is_null() {
            CloseHandle(job);
            return None;
        }
        let assigned = AssignProcessToJobObject(job, process);
        CloseHandle(process);
        if assigned == 0 {
            CloseHandle(job);
            return None;
        }
        Some(JobGuard(job))
    }
}

/// Kill a process and its descendants (Windows shims spawn Node children).
fn kill_process_tree(pid: u32) {
    #[cfg(windows)]
    {
        let _ = Command::new("taskkill")
            .args(["/PID", &pid.to_string(), "/T", "/F"])
            .stdout(Stdio::null())
            .stderr(Stdio::null())
            .status();
    }
    #[cfg(not(windows))]
    {
        let _ = Command::new("kill").args(["-9", &pid.to_string()]).status();
    }
}

/// Join a pipe reader without letting a surviving descendant block the caller.
fn join_reader(handle: std::thread::JoinHandle<Vec<u8>>, timeout: Duration) -> Vec<u8> {
    let (sender, receiver) = std::sync::mpsc::channel();
    std::thread::spawn(move || {
        let _ = sender.send(handle.join().unwrap_or_default());
    });
    receiver.recv_timeout(timeout).unwrap_or_default()
}

/// Run a child with a hard deadline; on timeout the whole tree is killed and reaped.
fn run_with_timeout(
    dir: PathBuf,
    args: &[String],
    timeout: Duration,
) -> Result<std::process::Output, String> {
    let mut child = python_command()
        .args(args)
        .current_dir(&dir)
        .stdout(Stdio::piped())
        .stderr(Stdio::piped())
        .spawn()
        .map_err(|error| error.to_string())?;
    let mut stdout = child.stdout.take().ok_or("child stdout unavailable")?;
    let mut stderr = child.stderr.take().ok_or("child stderr unavailable")?;
    #[cfg(windows)]
    let job = create_kill_on_close_job(child.id());
    let stdout_reader = std::thread::spawn(move || {
        let mut buffer = Vec::new();
        let _ = stdout.read_to_end(&mut buffer);
        buffer
    });
    let stderr_reader = std::thread::spawn(move || {
        let mut buffer = Vec::new();
        let _ = stderr.read_to_end(&mut buffer);
        buffer
    });
    let deadline = std::time::Instant::now() + timeout;
    loop {
        match child.try_wait().map_err(|error| error.to_string())? {
            Some(status) => {
                // A lingering descendant may still hold the pipes; bound the drain and
                // let the job guard (Windows) kill it when this function returns.
                let stdout = join_reader(stdout_reader, Duration::from_secs(2));
                let stderr = join_reader(stderr_reader, Duration::from_secs(2));
                return Ok(std::process::Output {
                    status,
                    stdout,
                    stderr,
                });
            }
            None if std::time::Instant::now() >= deadline => {
                #[cfg(windows)]
                if let Some(job) = &job {
                    unsafe {
                        windows_sys::Win32::System::JobObjects::TerminateJobObject(job.0, 1);
                    }
                }
                kill_process_tree(child.id());
                let _ = child.kill();
                let _ = child.wait();
                let _ = join_reader(stdout_reader, Duration::from_secs(2));
                let _ = join_reader(stderr_reader, Duration::from_secs(2));
                return Err(format!(
                    "command timed out after {}s and its tree was killed",
                    timeout.as_secs()
                ));
            }
            None => std::thread::sleep(Duration::from_millis(25)),
        }
    }
}

async fn run_probe(root: &Path, mode: &str, path: Option<&Path>) -> Result<Value, String> {
    run_probe_with(root, mode, path, &[]).await
}

async fn run_probe_with(
    root: &Path,
    mode: &str,
    path: Option<&Path>,
    extra: &[String],
) -> Result<Value, String> {
    let mut args = vec![
        root.join("dashboard/probe.py")
            .to_string_lossy()
            .to_string(),
        mode.to_string(),
    ];
    if let Some(path) = path {
        args.push(path.to_string_lossy().to_string());
    }
    args.extend(extra.iter().cloned());
    let output = run_cli(root, args, 90).await?;
    let text = String::from_utf8_lossy(&output.stdout);
    serde_json::from_str(&text).map_err(|error| format!("probe output was not JSON: {error}"))
}

async fn validate_series_value(root: &Path, series: &Value) -> Result<Value, String> {
    let tmp_dir = root.join("dashboard").join(".tmp");
    fs::create_dir_all(&tmp_dir).map_err(|error| error.to_string())?;
    let stamp = SystemTime::now()
        .duration_since(UNIX_EPOCH)
        .map(|value| value.as_nanos())
        .unwrap_or(0);
    let path = tmp_dir.join(format!("series-{stamp}.json"));
    fs::write(
        &path,
        serde_json::to_string_pretty(series).map_err(|error| error.to_string())?,
    )
    .map_err(|error| error.to_string())?;
    let result = run_probe(root, "validate", Some(&path)).await;
    let _ = fs::remove_file(&path);
    result
}

async fn index() -> Html<&'static str> {
    Html(INDEX)
}

async fn api_state(State(state): State<Arc<AppState>>) -> ApiResult {
    let plans: Vec<&str> = DOC_ALLOWLIST
        .iter()
        .copied()
        .filter(|name| state.root.join(name).exists())
        .collect();
    Ok(Json(json!({
        "root": state.root.to_string_lossy(),
        "series": list_series(&state.root),
        "plans": plans,
        "pipeline": [
            {"stage": "inputs", "detail": "series/<slug>/series.json + script.md (reviewed, hashed)"},
            {"stage": "plan", "detail": "validate 1-32 segments, price the run, enforce budget"},
            {"stage": "preflight", "detail": "keys, quotas, balances, disk, binaries"},
            {"stage": "previz", "detail": "N Blender previz clips, 15 s each, 480x854 (JANCTION cloud or local sculta)"},
            {"stage": "voice", "detail": "N ElevenLabs chunks, 10.0-14.5 s target"},
            {"stage": "clips", "detail": "N KIE Seedance 2 Mini 480p restyles"},
            {"stage": "assembly", "detail": "cards + concat + voice mux at -14 LUFS"},
            {"stage": "check", "detail": "frames, black runs, silence, loudness, SHA256 bindings"}
        ],
        "duration_table": duration_table(),
    })))
}

async fn api_series(
    State(state): State<Arc<AppState>>,
    Query(query): Query<HashMap<String, String>>,
) -> ApiResult {
    let id = query
        .get("id")
        .ok_or_else(|| bad("id is required"))?
        .clone();
    if !safe_slug(&id) {
        return Err(bad("invalid series id"));
    }
    let base = pipeline_dir(&state.root).join("series").join(&id);
    if !base.is_dir() {
        return Err((StatusCode::NOT_FOUND, "no such series".to_string()));
    }
    let read = |name: &str| fs::read_to_string(base.join(name)).ok();
    let script = read("script.md");
    let script_sha = match &script {
        Some(_) => run_probe(&state.root, "hash", Some(&base.join("script.md")))
            .await
            .ok()
            .and_then(|value| value.get("sha256").cloned()),
        None => None,
    };
    let review_binding = run_probe(&state.root, "review", Some(&base.join("series.json")))
        .await
        .ok()
        .and_then(|value| value.get("review").cloned())
        .filter(|value| !value.is_null());
    let series_sha = run_probe(&state.root, "hash", Some(&base.join("series.json")))
        .await
        .ok()
        .and_then(|value| value.get("sha256").cloned());
    Ok(Json(json!({
        "id": id,
        "series": read("series.json")
            .and_then(|text| serde_json::from_str::<Value>(&text).ok())
            .as_ref()
            .map(redact_series),
        "script": script,
        "script_sha256": script_sha,
        "series_sha256": series_sha,
        "review_binding": review_binding,
        "review": read("REVIEW.md"),
    })))
}

async fn api_plan(
    State(state): State<Arc<AppState>>,
    Query(query): Query<HashMap<String, String>>,
) -> ApiResult {
    let id = query
        .get("id")
        .ok_or_else(|| bad("id is required"))?
        .clone();
    if !safe_slug(&id) {
        return Err(bad("invalid series id"));
    }
    let series_path = format!("series/{id}/series.json");
    let series = read_json(&pipeline_dir(&state.root).join(&series_path))
        .ok_or_else(|| (StatusCode::NOT_FOUND, "series.json missing".to_string()))?;
    let run_id = series
        .get("run_id")
        .and_then(|value| value.as_str())
        .unwrap_or("plan");
    if !safe_slug(run_id) {
        return Err(bad("series run_id is not a safe component"));
    }
    let out = format!("runs/{id}/{run_id}");
    let provider = match query.get("provider").map(|value| value.as_str()) {
        None | Some("janction") => "janction",
        Some("sculta") => "sculta",
        Some("threejs") => "threejs",
        Some(_) => return Err(bad("provider must be janction, sculta or threejs")),
    };
    let args = vec![
        "short_pipeline.py".to_string(),
        "plan".to_string(),
        "--series".to_string(),
        series_path,
        "--out".to_string(),
        out,
        "--dry-run".to_string(),
        "--previz-provider".to_string(),
        provider.to_string(),
    ];
    let output = run_cli(&state.root, args, 60).await.map_err(server_error)?;
    let stdout = String::from_utf8_lossy(&output.stdout).to_string();
    let plan = serde_json::from_str::<Value>(&stdout).ok();
    Ok(Json(json!({
        "exit_code": output.status.code(),
        "plan": plan,
        "stdout": if plan.is_some() { Value::Null } else { Value::String(stdout) },
        "stderr": String::from_utf8_lossy(&output.stderr),
    })))
}

async fn api_preflight(
    State(state): State<Arc<AppState>>,
    Query(query): Query<HashMap<String, String>>,
) -> ApiResult {
    let provider = match query.get("provider").map(|value| value.as_str()) {
        None | Some("janction") => "janction",
        Some("sculta") => "sculta",
        Some("threejs") => "threejs",
        Some(_) => return Err(bad("provider must be janction, sculta or threejs")),
    };
    let series_path = match query.get("id") {
        None => None,
        Some(id) => {
            if !safe_slug(id) {
                return Err(bad("invalid series id"));
            }
            Some(
                pipeline_dir(&state.root)
                    .join("series")
                    .join(id)
                    .join("series.json"),
            )
        }
    };
    let value = run_probe_with(
        &state.root,
        "preflight",
        series_path.as_deref(),
        &[provider.to_string()],
    )
    .await
    .map_err(server_error)?;
    Ok(Json(value))
}

async fn api_prices(State(_state): State<Arc<AppState>>) -> ApiResult {
    Ok(Json(json!({
        "verified_at": "2026-11-28",
        "note": "Fallback constants are the same ones long_pipeline.py uses; the CLI dry-run is authoritative.",
        "items": [
            {
                "provider": "KIE",
                "item": "Seedance 2 Mini 480p, 15 s task",
                "formula": "30 billed s x 2.4 credits x $0.005",
                "unit": "72 credits per task",
                "usd_per_task": 0.36,
                "source": "https://kie.ai/seedance-2-mini",
                "fallback": "KIE_TASK_CREDITS = 72, USD_PER_CREDIT = 0.005"
            },
            {
                "provider": "JANCTION",
                "item": "Blender previz, 480x854, 360 frames, EEVEE",
                "formula": "360 frames x 0.525 GPU-s x 0.1 JPY",
                "unit": "18.9 JPY per task (measured rate)",
                "usd_per_task": 0.12,
                "source": "https://render.janction.jp/benchmarks",
                "fallback": "JANCTION_GPU_SECONDS_PER_FRAME = 0.525; 605 JPY / 32 jobs measured"
            },
            {
                "provider": "ElevenLabs",
                "item": "TTS, eleven_multilingual_v2",
                "formula": "narration characters x $0.0002",
                "unit": "$0.0002 per character (Starter)",
                "usd_per_task": 0.0002,
                "source": "https://elevenlabs.io/pricing",
                "fallback": "TTS_USD_PER_CREDIT = 0.0002; free quota 10,000 characters"
            }
        ],
        "budget_frame": {"monthly_eur": 50, "note": "PLAN-8MIN assumption; short episodes cost about $3.10 each"},
        "balances_endpoint": "/api/preflight",
        "duration_table": duration_table(),
    })))
}

fn v2_ir_path(pipeline_root: &Path, id: &str) -> Result<PathBuf, String> {
    if !safe_slug(id) {
        return Err("invalid series id".into());
    }
    Ok(pipeline_root
        .join("series")
        .join(id)
        .join("cinematic.ir.json"))
}

async fn v2_call(root: &Path, args: Vec<String>, secrets: &[String]) -> ApiResult {
    let output = run_cli(root, args, 120).await.map_err(server_error)?;
    let stdout = String::from_utf8_lossy(&output.stdout).to_string();
    let stderr = String::from_utf8_lossy(&output.stderr).to_string();
    if !output.status.success() {
        let text = if stderr.trim().is_empty() {
            stdout
        } else {
            stderr
        };
        return Err((StatusCode::CONFLICT, redact_text(text.trim(), secrets)));
    }
    serde_json::from_str(&stdout).map(Json).map_err(|error| {
        (
            StatusCode::BAD_GATEWAY,
            format!("CLI returned invalid JSON: {error}"),
        )
    })
}

fn v2_run_dirs(
    root: &Path,
    id: &str,
    run: &str,
) -> Result<(PathBuf, PathBuf), (StatusCode, String)> {
    let pipeline_root = pipeline_dir(root);
    let run_dir = safe_run_path(&pipeline_root, &format!("runs/{id}/{run}"), id).map_err(bad)?;
    let ir = v2_ir_path(&pipeline_root, id).map_err(bad)?;
    if !ir.exists() {
        return Err((
            StatusCode::NOT_FOUND,
            "series has no cinematic.ir.json".into(),
        ));
    }
    Ok((run_dir, ir))
}

async fn api_v2_timeline(
    State(state): State<Arc<AppState>>,
    Query(query): Query<HashMap<String, String>>,
) -> ApiResult {
    let id = query.get("id").ok_or_else(|| bad("id is required"))?;
    let run = query.get("run").ok_or_else(|| bad("run is required"))?;
    let (run_dir, ir) = v2_run_dirs(&state.root, id, run)?;
    let args = v2_args("timeline", &run_dir, &ir, &json!({})).map_err(bad)?;
    v2_call(&state.root, args, &state.secrets).await
}

async fn api_v2_action(State(state): State<Arc<AppState>>, Json(body): Json<Value>) -> ApiResult {
    let id = body
        .get("id")
        .and_then(|value| value.as_str())
        .ok_or_else(|| bad("id is required"))?;
    let run = body
        .get("run")
        .and_then(|value| value.as_str())
        .ok_or_else(|| bad("run is required"))?;
    let verb = body
        .get("verb")
        .and_then(|value| value.as_str())
        .ok_or_else(|| bad("verb is required"))?;
    let (run_dir, ir) = v2_run_dirs(&state.root, id, run)?;
    if let Some(clip) = body.get("clip").and_then(|value| value.as_str()) {
        let root = fs::canonicalize(&state.root).unwrap_or_else(|_| state.root.clone());
        let path = fs::canonicalize(clip).map_err(|_| bad("clip does not exist"))?;
        if !path.starts_with(&root) {
            return Err((
                StatusCode::FORBIDDEN,
                "clip must be inside the repository".into(),
            ));
        }
    }
    let args = v2_args(verb, &run_dir, &ir, &body).map_err(bad)?;
    v2_call(&state.root, args, &state.secrets).await
}

async fn api_v2_media(
    State(state): State<Arc<AppState>>,
    Query(query): Query<HashMap<String, String>>,
) -> Result<Response, (StatusCode, String)> {
    let id = query.get("id").ok_or_else(|| bad("id is required"))?;
    let run = query.get("run").ok_or_else(|| bad("run is required"))?;
    let file = query.get("file").ok_or_else(|| bad("file is required"))?;
    let (run_dir, ir) = v2_run_dirs(&state.root, id, run)?;
    let path = safe_run_file(&run_dir, file).map_err(bad)?;
    if !path.exists() {
        return Err((StatusCode::NOT_FOUND, "artifact missing".into()));
    }
    let gate = json!({"file": path.to_string_lossy()});
    let args = v2_args("media-gate", &run_dir, &ir, &gate).map_err(bad)?;
    let output = run_cli(&state.root, args, 60).await.map_err(server_error)?;
    if !output.status.success() {
        let text = String::from_utf8_lossy(&output.stderr);
        return Err((
            StatusCode::FORBIDDEN,
            redact_text(text.trim(), &state.secrets),
        ));
    }
    let bytes = fs::read(&path).map_err(server_error)?;
    Ok(([(header::CONTENT_TYPE, "video/mp4")], bytes).into_response())
}

async fn api_plan_doc(
    State(state): State<Arc<AppState>>,
    Query(query): Query<HashMap<String, String>>,
) -> ApiResult {
    let name = query.get("name").ok_or_else(|| bad("name is required"))?;
    if !DOC_ALLOWLIST.contains(&name.as_str()) {
        return Err((StatusCode::FORBIDDEN, "document is not allowlisted".into()));
    }
    let text = fs::read_to_string(state.root.join(name))
        .map_err(|_| (StatusCode::NOT_FOUND, "document missing".to_string()))?;
    Ok(Json(json!({"name": name, "text": text})))
}

fn read_confined_json(run_dir: &Path, rel: &str, limit: Option<u64>) -> Option<Value> {
    let canonical_root = fs::canonicalize(run_dir).ok()?;
    let path = run_dir.join(rel);
    let metadata = fs::symlink_metadata(&path).ok()?;
    if metadata.file_type().is_symlink() || !metadata.is_file() {
        return None;
    }
    if let Some(limit) = limit {
        if metadata.len() > limit {
            return None;
        }
    }
    let canonical = fs::canonicalize(&path).ok()?;
    if !canonical.starts_with(&canonical_root) {
        return None;
    }
    let bytes = fs::read(&canonical).ok()?;
    serde_json::from_slice(&bytes).ok()
}

fn project_run(
    episode: Option<&Value>,
    render_state: Option<&Value>,
    ledger: Option<&Value>,
    record: Option<&Value>,
    approvals: Option<&Value>,
) -> Value {
    let specs = episode
        .and_then(|value| value.get("shots"))
        .and_then(|value| value.as_array())
        .cloned()
        .unwrap_or_default();
    let entries = ledger
        .and_then(|value| value.get("entries"))
        .and_then(|value| value.as_array())
        .cloned()
        .unwrap_or_default();
    let ledger_at = entries
        .iter()
        .filter_map(|entry| entry.get("at").and_then(|value| value.as_str()))
        .max()
        .map(|value| value.to_string());
    let mut shots_out = Vec::new();
    let mut rendered_count = 0usize;
    let mut accepted_count = 0usize;
    let mut last_update: Option<String> = ledger_at.clone();
    let mut remedy = String::new();
    for (index, spec) in specs.iter().enumerate() {
        let shot_id = spec
            .get("shot_id")
            .and_then(|value| value.as_str())
            .unwrap_or("")
            .to_string();
        let start = spec
            .get("start")
            .or_else(|| spec.get("start_frame"))
            .and_then(|value| value.as_i64());
        let end = spec
            .get("end")
            .or_else(|| spec.get("end_frame"))
            .and_then(|value| value.as_i64());
        let entry = render_state.and_then(|state| state.get(&shot_id));
        let approval = approvals.and_then(|value| value.get(&shot_id));
        let ordinal = (index + 1) as i64;
        let shot_entries: Vec<&Value> = entries
            .iter()
            .filter(|entry| {
                entry.get("ordinal").and_then(|value| value.as_i64()) == Some(ordinal)
            })
            .collect();
        let shot_state = if approval
            .and_then(|value| value.get("verdict"))
            .and_then(|value| value.as_str())
            == Some("APPROVED")
        {
            "reviewed"
        } else if let Some(entry) = entry {
            if entry.get("status").and_then(|value| value.as_str()) == Some("failed") {
                "failed"
            } else if entry.get("reviewed").and_then(|value| value.as_bool()) == Some(true) {
                "reviewed"
            } else if entry.get("cache_hit").and_then(|value| value.as_bool()) == Some(true) {
                "cached"
            } else {
                "rendered"
            }
        } else if shot_entries.iter().any(|entry| {
            matches!(
                entry.get("state").and_then(|value| value.as_str()),
                Some("unknown") | Some("failed")
            )
        }) {
            "failed"
        } else if shot_entries
            .iter()
            .any(|entry| entry.get("state").and_then(|value| value.as_str()) == Some("intent"))
        {
            "rendering"
        } else if shot_entries
            .iter()
            .any(|entry| entry.get("state").and_then(|value| value.as_str()) == Some("committed"))
        {
            "rendered"
        } else {
            "queued"
        };
        if matches!(shot_state, "rendered" | "cached" | "reviewed") {
            rendered_count += 1;
        }
        if shot_state == "reviewed" {
            accepted_count += 1;
        }
        let updated = approval
            .and_then(|value| value.get("created_at"))
            .and_then(|value| value.as_str())
            .or_else(|| {
                entry
                    .and_then(|value| value.get("updated_at").or_else(|| value.get("at")))
                    .and_then(|value| value.as_str())
            })
            .or_else(|| {
                shot_entries
                    .iter()
                    .filter_map(|entry| entry.get("at").and_then(|value| value.as_str()))
                    .max()
            })
            .or_else(|| {
                record
                    .and_then(|value| value.get("updated_at"))
                    .and_then(|value| value.as_str())
            })
            .map(|value| value.to_string());
        if let Some(value) = &updated {
            if last_update.as_deref().map(|old| value.as_str() > old).unwrap_or(true) {
                last_update = Some(value.clone());
            }
        }
        let approval_note = approval
            .filter(|value| value.get("verdict").and_then(|v| v.as_str()) != Some("APPROVED"))
            .and_then(|value| value.get("note"))
            .and_then(|value| value.as_str());
        let shot_remedy: String = if shot_state == "reviewed" {
            String::new()
        } else {
            approval_note
                .or_else(|| entry.and_then(|value| value.get("remedy").or_else(|| value.get("error")))
                    .and_then(|value| value.as_str()))
                .or_else(|| {
                    shot_entries
                        .iter()
                        .find_map(|entry| entry.get("note").and_then(|value| value.as_str()))
                })
                .unwrap_or("")
                .chars()
                .take(160)
                .collect()
        };
        if remedy.is_empty() && !shot_remedy.is_empty() {
            remedy = shot_remedy.clone();
        }
        shots_out.push(json!({
            "shot_id": shot_id,
            "start_frame": start,
            "end_frame": end,
            "state": shot_state,
            "last_update": updated,
            "remedy": shot_remedy,
        }));
    }
    let stale = render_state
        .and_then(|value| value.get("stale"))
        .and_then(|value| value.as_bool())
        == Some(true)
        || record
            .and_then(|value| value.get("stale"))
            .and_then(|value| value.as_bool())
            == Some(true);
    let source_present = render_state.is_some()
        || record.is_some()
        || ledger.is_some()
        || approvals.and_then(|value| value.as_object()).map(|map| !map.is_empty()).unwrap_or(false);
    let any_timestamp = last_update.is_some();
    let status = if stale {
        "stale"
    } else if !source_present || specs.is_empty() || !any_timestamp {
        "unknown"
    } else {
        "current"
    };
    json!({
        "report": {"status": status, "last_update": last_update, "remedy": remedy},
        "progress": {"rendered_count": rendered_count, "accepted_count": accepted_count},
        "shots": shots_out,
    })
}

async fn api_run_state(
    State(state): State<Arc<AppState>>,
    Query(query): Query<HashMap<String, String>>,
) -> ApiResult {
    let id = query.get("id").ok_or_else(|| bad("id is required"))?;
    let run = query.get("run").ok_or_else(|| bad("run is required"))?;
    let dir = confined_run_dir(&state.root, id, run)?;
    let ledger = read_confined_json(&dir, "ledger.json", None);
    let live_ledger = if ledger.is_some() {
        run_probe(&state.root, "ledger", Some(&dir)).await.ok()
    } else {
        None
    };
    let mut approval = read_confined_json(&dir, "approval.json", None);
    let mut record = read_confined_json(&dir, "long-run.json", None);
    let mut uploads = read_confined_json(&dir, "uploads.json", None);
    let mut assembly = read_confined_json(&dir, "assembly.json", None);
    let mut episode = read_confined_json(&dir, "episode.json", None);
    let mut render_state = read_confined_json(&dir, "asset_render_state.json", None);
    let mut shot_approvals = serde_json::Map::new();
    if let Some(specs) = episode
        .as_ref()
        .and_then(|value| value.get("shots"))
        .and_then(|value| value.as_array())
    {
        for spec in specs {
            if let Some(shot_id) = spec.get("shot_id").and_then(|value| value.as_str()) {
                if !safe_slug(shot_id) {
                    continue;
                }
                if let Some(mut value) = read_confined_json(
                    &dir,
                    &format!("shots/{shot_id}/approval.json"),
                    None,
                ) {
                    redact_value(&mut value, &state.secrets);
                    shot_approvals.insert(shot_id.to_string(), value);
                }
            }
        }
    }
    let mut ledger_view = ledger.clone();
    for value in [
        &mut approval,
        &mut record,
        &mut uploads,
        &mut assembly,
        &mut ledger_view,
        &mut episode,
        &mut render_state,
    ]
    .into_iter()
    .flatten()
    {
        redact_value(value, &state.secrets);
    }
    let approvals_value = if shot_approvals.is_empty() {
        None
    } else {
        Some(Value::Object(shot_approvals))
    };
    let counts = ledger
        .as_ref()
        .and_then(|value| value.get("entries"))
        .and_then(|value| value.as_array())
        .map(|entries| {
            let mut counts: HashMap<String, i64> = HashMap::new();
            for entry in entries {
                if let Some(state) = entry.get("state").and_then(|value| value.as_str()) {
                    *counts.entry(state.to_string()).or_insert(0) += 1;
                }
            }
            json!(counts)
        });
    let projection = project_run(
        episode.as_ref(),
        render_state.as_ref(),
        ledger_view.as_ref(),
        record.as_ref(),
        approvals_value.as_ref(),
    );
    Ok(Json(json!({
        "id": id,
        "run": run,
        "approval": approval,
        "ledger_counts": counts,
        "ledger_state": live_ledger.as_ref().and_then(|value| value.get("state")).cloned(),
        "ledger_entries": live_ledger.as_ref().and_then(|value| value.get("entries")).cloned(),
        "ledger": ledger_view,
        "record": record,
        "uploads": uploads,
        "assembly": assembly,
        "shots": projection.get("shots").cloned(),
        "progress": projection.get("progress").cloned(),
        "report": projection.get("report").cloned(),
        "stages": {
            "previz": count_artifacts(&dir.join("previz"), "previz_", ".mp4"),
            "voice": count_artifacts(&dir.join("voice"), "voice_", ".mp3"),
            "clips": count_artifacts(&dir.join("clips"), "clip_", ".mp4"),
            "cards": count_artifacts(&dir.join("cards"), "", ".mp4"),
        },
        "final": dir.join("final.mp4").to_string_lossy(),
        "final_exists": dir.join("final.mp4").exists(),
    })))
}

/// Resolve runs/<id>/<run> under the pipeline root and refuse anything that escapes it.
fn confined_run_dir(root: &Path, id: &str, run: &str) -> Result<PathBuf, (StatusCode, String)> {
    let run_dir = safe_run_path(&pipeline_dir(root), &format!("runs/{id}/{run}"), id).map_err(bad)?;
    if run_dir.exists() {
        let canonical_root = fs::canonicalize(root).unwrap_or_else(|_| root.to_path_buf());
        let canonical_run =
            fs::canonicalize(&run_dir).map_err(|_| bad("run directory does not resolve"))?;
        if !canonical_run.starts_with(&canonical_root) {
            return Err(bad("run directory resolves outside the repository"));
        }
    }
    Ok(run_dir)
}

/// Read a fixed-name artifact from the run directory. Missing is None; symlinks and
/// non-files are refused; an optional byte limit is enforced before reading.
fn read_run_file(
    run_dir: &Path,
    name: &str,
    limit: Option<u64>,
) -> Result<Option<Vec<u8>>, (StatusCode, String)> {
    let path = run_dir.join(name);
    let metadata = match fs::symlink_metadata(&path) {
        Ok(metadata) => metadata,
        Err(_) => return Ok(None),
    };
    if metadata.file_type().is_symlink() {
        return Err(bad(format!("{name} must not be a symlink")));
    }
    if !metadata.is_file() {
        return Err(bad(format!("{name} is not a regular file")));
    }
    if let Some(limit) = limit {
        if metadata.len() > limit {
            return Err((
                StatusCode::PAYLOAD_TOO_LARGE,
                format!("{name} exceeds the {limit}-byte limit"),
            ));
        }
    }
    fs::read(&path)
        .map(Some)
        .map_err(|error| server_error(format!("cannot read {name}: {error}")))
}

const SHA256_K: [u32; 64] = [
    0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4,
    0xab1c5ed5, 0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe,
    0x9bdc06a7, 0xc19bf174, 0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f,
    0x4a7484aa, 0x5cb0a9dc, 0x76f988da, 0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7,
    0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967, 0x27b70a85, 0x2e1b2138, 0x4d2c6dfc,
    0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85, 0xa2bfe8a1, 0xa81a664b,
    0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070, 0x19a4c116,
    0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
    0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7,
    0xc67178f2,
];

/// Incremental SHA-256: the caller feeds chunks, nothing is held whole.
struct Sha256 {
    state: [u32; 8],
    buffer: [u8; 64],
    buffered: usize,
    length: u64,
}

impl Sha256 {
    fn new() -> Self {
        Self {
            state: [
                0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c,
                0x1f83d9ab, 0x5be0cd19,
            ],
            buffer: [0; 64],
            buffered: 0,
            length: 0,
        }
    }

    fn compress(&mut self, block: &[u8; 64]) {
        let mut w = [0u32; 64];
        for (i, word) in block.chunks(4).enumerate() {
            w[i] = u32::from_be_bytes([word[0], word[1], word[2], word[3]]);
        }
        for i in 16..64 {
            let s0 = w[i - 15].rotate_right(7) ^ w[i - 15].rotate_right(18) ^ (w[i - 15] >> 3);
            let s1 = w[i - 2].rotate_right(17) ^ w[i - 2].rotate_right(19) ^ (w[i - 2] >> 10);
            w[i] = w[i - 16]
                .wrapping_add(s0)
                .wrapping_add(w[i - 7])
                .wrapping_add(s1);
        }
        let [mut a, mut b, mut c, mut d, mut e, mut f, mut g, mut hh] = self.state;
        for i in 0..64 {
            let s1 = e.rotate_right(6) ^ e.rotate_right(11) ^ e.rotate_right(25);
            let ch = (e & f) ^ (!e & g);
            let t1 = hh
                .wrapping_add(s1)
                .wrapping_add(ch)
                .wrapping_add(SHA256_K[i])
                .wrapping_add(w[i]);
            let s0 = a.rotate_right(2) ^ a.rotate_right(13) ^ a.rotate_right(22);
            let maj = (a & b) ^ (a & c) ^ (b & c);
            let t2 = s0.wrapping_add(maj);
            hh = g;
            g = f;
            f = e;
            e = d.wrapping_add(t1);
            d = c;
            c = b;
            b = a;
            a = t1.wrapping_add(t2);
        }
        self.state[0] = self.state[0].wrapping_add(a);
        self.state[1] = self.state[1].wrapping_add(b);
        self.state[2] = self.state[2].wrapping_add(c);
        self.state[3] = self.state[3].wrapping_add(d);
        self.state[4] = self.state[4].wrapping_add(e);
        self.state[5] = self.state[5].wrapping_add(f);
        self.state[6] = self.state[6].wrapping_add(g);
        self.state[7] = self.state[7].wrapping_add(hh);
    }

    fn update(&mut self, mut data: &[u8]) {
        self.length = self.length.wrapping_add(data.len() as u64);
        if self.buffered > 0 {
            let take = (64 - self.buffered).min(data.len());
            self.buffer[self.buffered..self.buffered + take].copy_from_slice(&data[..take]);
            self.buffered += take;
            data = &data[take..];
            if self.buffered == 64 {
                let block = self.buffer;
                self.compress(&block);
                self.buffered = 0;
            }
        }
        let mut chunks = data.chunks_exact(64);
        for block in &mut chunks {
            let block: &[u8; 64] = block.try_into().expect("64-byte chunk");
            self.compress(block);
        }
        let rest = chunks.remainder();
        if !rest.is_empty() {
            self.buffer[..rest.len()].copy_from_slice(rest);
            self.buffered = rest.len();
        }
    }

    fn finish(mut self) -> [u8; 32] {
        let bit_len = self.length.wrapping_mul(8);
        let pad_len = if self.buffered < 56 {
            56 - self.buffered
        } else {
            120 - self.buffered
        };
        let mut padding = [0u8; 120];
        padding[0] = 0x80;
        self.update(&padding[..pad_len]);
        self.update(&bit_len.to_be_bytes());
        let mut out = [0u8; 32];
        for (i, word) in self.state.iter().enumerate() {
            out[i * 4..i * 4 + 4].copy_from_slice(&word.to_be_bytes());
        }
        out
    }
}

fn hex(bytes: &[u8]) -> String {
    bytes.iter().map(|byte| format!("{byte:02x}")).collect()
}

#[cfg(test)]
fn sha256_hex(data: &[u8]) -> String {
    let mut hasher = Sha256::new();
    hasher.update(data);
    hex(&hasher.finish())
}

/// Stream one fixed-name file through SHA-256 in 64 KiB chunks; no size cap and no
/// full-buffer copy. Missing is null; symlinks and non-files are refused.
fn hash_run_file(run_dir: &Path, name: &str) -> Result<Value, (StatusCode, String)> {
    let path = run_dir.join(name);
    let metadata = match fs::symlink_metadata(&path) {
        Ok(metadata) => metadata,
        Err(_) => return Ok(Value::Null),
    };
    if metadata.file_type().is_symlink() {
        return Err(bad(format!("{name} must not be a symlink")));
    }
    if !metadata.is_file() {
        return Err(bad(format!("{name} is not a regular file")));
    }
    let mut file =
        fs::File::open(&path).map_err(|error| server_error(format!("cannot read {name}: {error}")))?;
    let mut hasher = Sha256::new();
    let mut chunk = [0u8; 64 * 1024];
    loop {
        let read = file
            .read(&mut chunk)
            .map_err(|error| server_error(format!("cannot read {name}: {error}")))?;
        if read == 0 {
            break;
        }
        hasher.update(&chunk[..read]);
    }
    Ok(json!(hex(&hasher.finish())))
}

/// Hashes only: contents are never parsed or returned.
fn provenance(run_dir: &Path) -> Result<Value, (StatusCode, String)> {
    Ok(json!({
        "approval_v2_sha256": hash_run_file(run_dir, "approval_v2.json")?,
        "series_snapshot_sha256": hash_run_file(run_dir, "series.snapshot.json")?,
        "captions_srt_sha256": hash_run_file(run_dir, "captions.srt")?,
        "captions_ass_sha256": hash_run_file(run_dir, "captions.ass")?,
    }))
}

/// SRT cue start: `HH:MM:SS,mmm --> HH:MM:SS,mmm`. Arrows inside subtitle text
/// do not match the timestamp shape.
fn srt_stamp(value: &str) -> bool {
    let bytes = value.as_bytes();
    bytes.len() >= 12
        && bytes[2] == b':'
        && bytes[5] == b':'
        && bytes[8] == b','
        && bytes[..12]
            .iter()
            .enumerate()
            .all(|(i, byte)| matches!(i, 2 | 5 | 8) || byte.is_ascii_digit())
}

fn count_srt_cues(text: &str) -> usize {
    text.lines()
        .filter(|line| match line.trim().split_once(" --> ") {
            Some((start, end)) => srt_stamp(start) && srt_stamp(end),
            None => false,
        })
        .count()
}

/// `HH:MM:SS,mmm` to seconds; None when the stamp is not that shape.
fn srt_seconds(stamp: &str) -> Option<f64> {
    if !srt_stamp(stamp) {
        return None;
    }
    let (clock, millis) = stamp.split_once(',')?;
    let mut parts = clock.split(':');
    let hours: f64 = parts.next()?.parse().ok()?;
    let minutes: f64 = parts.next()?.parse().ok()?;
    let seconds: f64 = parts.next()?.parse().ok()?;
    let millis: f64 = millis.parse().ok()?;
    Some(hours * 3600.0 + minutes * 60.0 + seconds + millis / 1000.0)
}

/// Cue spans in file order; `index` is the 1-based cue ordinal.
fn srt_cues(text: &str) -> Vec<Value> {
    let mut cues = Vec::new();
    for line in text.lines() {
        if let Some((start, end)) = line.trim().split_once(" --> ") {
            if let (Some(start), Some(end)) = (srt_seconds(start), srt_seconds(end)) {
                cues.push(json!({
                    "index": cues.len() + 1,
                    "start_seconds": start,
                    "end_seconds": end,
                }));
            }
        }
    }
    cues
}

fn count_ass_cues(text: &str) -> usize {
    text.lines()
        .filter(|line| line.trim_start().starts_with("Dialogue:"))
        .count()
}

/// Read-only view of the run's captions.srt / captions.ass, if either exists.
fn captions_view(root: &Path, id: &str, run: &str) -> Result<Value, (StatusCode, String)> {
    let run_dir = confined_run_dir(root, id, run)?;
    let srt = read_run_file(&run_dir, "captions.srt", Some(CAPTION_LIMIT))?;
    let ass = read_run_file(&run_dir, "captions.ass", Some(CAPTION_LIMIT))?;
    if srt.is_none() && ass.is_none() {
        return Ok(json!({"captions": null}));
    }
    let srt_text = srt.map(|bytes| String::from_utf8_lossy(&bytes).into_owned());
    let ass_text = ass.map(|bytes| String::from_utf8_lossy(&bytes).into_owned());
    let cue_count = srt_text
        .as_deref()
        .map(count_srt_cues)
        .or_else(|| ass_text.as_deref().map(count_ass_cues))
        .unwrap_or(0);
    Ok(json!({"captions": {
        "cue_count": cue_count,
        "srt": srt_text,
        "ass": ass_text,
    }}))
}

async fn api_captions(
    State(state): State<Arc<AppState>>,
    Query(query): Query<HashMap<String, String>>,
) -> ApiResult {
    let id = query.get("id").ok_or_else(|| bad("id is required"))?;
    let run = query.get("run").ok_or_else(|| bad("run is required"))?;
    captions_view(&state.root, id, run).map(Json)
}

/// Cumulative frame intervals for the manifest's segments plus caption cue spans.
/// Segment starts are shifted by `card_frames` only when the manifest records it.
fn timeline_view(root: &Path, id: &str, run: &str) -> Result<Value, (StatusCode, String)> {
    let run_dir = confined_run_dir(root, id, run)?;
    let manifest = read_assembly_manifest(&run_dir)?;
    let srt = read_run_file(&run_dir, "captions.srt", Some(CAPTION_LIMIT))?;
    if manifest.is_none() && srt.is_none() {
        return Ok(json!({"timeline": null}));
    }
    let fps = manifest
        .as_ref()
        .and_then(|value| value.get("fps"))
        .and_then(Value::as_f64)
        .filter(|fps| fps.is_finite() && *fps > 0.0);
    let card_frames = manifest
        .as_ref()
        .and_then(|value| value.get("card_frames"))
        .and_then(Value::as_u64);
    let (origin, mut cursor) = match card_frames {
        Some(frames) => ("card_offset", frames),
        None => ("zero", 0),
    };
    let segments: Vec<Value> = manifest
        .as_ref()
        .and_then(|value| value.get("segments"))
        .and_then(Value::as_array)
        .map(|entries| {
            entries
                .iter()
                .map(|entry| {
                    let frames = entry.get("frames").and_then(Value::as_u64).unwrap_or(0);
                    let start_frame = cursor;
                    let end_frame = cursor.saturating_add(frames);
                    cursor = end_frame;
                    let seconds = |frame: u64| fps.map(|fps| frame as f64 / fps);
                    json!({
                        "ordinal": entry.get("ordinal").cloned().unwrap_or(Value::Null),
                        "shot_id": entry.get("shot_id").cloned().unwrap_or(Value::Null),
                        "start_frame": start_frame,
                        "end_frame": end_frame,
                        "frames": frames,
                        "start_seconds": seconds(start_frame),
                        "end_seconds": seconds(end_frame),
                    })
                })
                .collect()
        })
        .unwrap_or_default();
    let captions = srt.map(|bytes| Value::Array(srt_cues(&String::from_utf8_lossy(&bytes))));
    Ok(json!({"timeline": {
        "fps": manifest
            .as_ref()
            .and_then(|value| value.get("fps"))
            .cloned()
            .unwrap_or(Value::Null),
        "origin": origin,
        "segments": segments,
        "captions": captions,
    }}))
}

async fn api_timeline(
    State(state): State<Arc<AppState>>,
    Query(query): Query<HashMap<String, String>>,
) -> ApiResult {
    let id = query.get("id").ok_or_else(|| bad("id is required"))?;
    let run = query.get("run").ok_or_else(|| bad("run is required"))?;
    timeline_view(&state.root, id, run).map(Json)
}

/// Recorded ledger state only: amounts are read as stored, never repriced.
fn cost_view(
    root: &Path,
    id: &str,
    run: &str,
    secrets: &[String],
) -> Result<Value, (StatusCode, String)> {
    let run_dir = confined_run_dir(root, id, run)?;
    let Some(bytes) = read_run_file(&run_dir, "ledger.json", Some(CAPTION_LIMIT))? else {
        return Ok(json!({"cost": null}));
    };
    let ledger: Value = serde_json::from_str(&String::from_utf8_lossy(&bytes))
        .map_err(|error| server_error(format!("ledger.json is not valid JSON: {error}")))?;
    let mut totals: HashMap<String, f64> = HashMap::new();
    let mut entries = Vec::new();
    for entry in ledger
        .get("entries")
        .and_then(Value::as_array)
        .map(Vec::as_slice)
        .unwrap_or_default()
    {
        let Some(object) = entry.as_object() else {
            continue;
        };
        // The ledger records the amount as `usd`/`actual_usd`; expose it as `amount_usd`.
        let amount = ["amount_usd", "actual_usd", "usd"]
            .iter()
            .find_map(|name| object.get(*name).and_then(Value::as_f64));
        if let Some(state) = object.get("state").and_then(Value::as_str) {
            let total = totals.entry(state.to_string()).or_insert(0.0);
            if let Some(amount) = amount {
                *total += amount;
            }
        }
        let mut projected = serde_json::Map::new();
        for name in ["key", "state", "ordinal"] {
            if let Some(value) = object.get(name) {
                projected.insert(name.to_string(), value.clone());
            }
        }
        if let Some(amount) = amount {
            projected.insert("amount_usd".to_string(), json!(amount));
        }
        // The ledger calls this `stage`; the surface names it `kind`.
        if let Some(kind) = object.get("kind").or_else(|| object.get("stage")) {
            projected.insert("kind".to_string(), kind.clone());
        }
        entries.push(Value::Object(projected));
    }
    let mut value = json!({"cost": {
        "entries": entries,
        "totals_by_state": totals,
    }});
    redact_value(&mut value, secrets);
    Ok(value)
}

async fn api_cost(
    State(state): State<Arc<AppState>>,
    Query(query): Query<HashMap<String, String>>,
) -> ApiResult {
    let id = query.get("id").ok_or_else(|| bad("id is required"))?;
    let run = query.get("run").ok_or_else(|| bad("run is required"))?;
    cost_view(&state.root, id, run, &state.secrets).map(Json)
}

/// Parsed assembly.json inside a confined run directory; None when absent.
fn read_assembly_manifest(run_dir: &Path) -> Result<Option<Value>, (StatusCode, String)> {
    let manifest_path = run_dir.join("assembly.json");
    let metadata = match fs::symlink_metadata(&manifest_path) {
        Ok(metadata) => metadata,
        Err(_) => return Ok(None),
    };
    if metadata.file_type().is_symlink() {
        return Err(bad("assembly.json must not be a symlink"));
    }
    let text = fs::read_to_string(&manifest_path)
        .map_err(|error| server_error(format!("cannot read assembly.json: {error}")))?;
    serde_json::from_str(&text)
        .map(Some)
        .map_err(|error| server_error(format!("assembly.json is not valid JSON: {error}")))
}

/// Read-only view of runs/<series>/<run>/assembly.json. Nothing is recomputed: the
/// manifest's own fps/frames/segment/caption values are passed through or nulled.
fn assembly_view(root: &Path, id: &str, run: &str) -> Result<Value, (StatusCode, String)> {
    let run_dir = confined_run_dir(root, id, run)?;
    let manifest = match read_assembly_manifest(&run_dir)? {
        Some(manifest) => manifest,
        None => return Ok(json!({"assembly": null})),
    };
    let segments: Vec<Value> = manifest
        .get("segments")
        .and_then(Value::as_array)
        .map(|entries| {
            entries
                .iter()
                .map(|entry| {
                    json!({
                        "shot_id": entry.get("shot_id").cloned().unwrap_or(Value::Null),
                        "frames": entry.get("frames").cloned().unwrap_or(Value::Null),
                    })
                })
                .collect()
        })
        .unwrap_or_default();
    Ok(json!({
        "assembly": json!({
            "fps": manifest.get("fps").cloned().unwrap_or(Value::Null),
            "total_frames": manifest.get("total_frames").cloned().unwrap_or(Value::Null),
            "total_seconds": manifest.get("total_seconds").cloned().unwrap_or(Value::Null),
            "segment_count": segments.len(),
            "segments": segments,
            "captions": manifest.get("captions").cloned().unwrap_or(Value::Null),
        }),
        "provenance": provenance(&run_dir)?,
    }))
}

async fn api_assembly(
    State(state): State<Arc<AppState>>,
    Query(query): Query<HashMap<String, String>>,
) -> ApiResult {
    let id = query.get("id").ok_or_else(|| bad("id is required"))?;
    let run = query.get("run").ok_or_else(|| bad("run is required"))?;
    assembly_view(&state.root, id, run).map(Json)
}

async fn api_job(
    State(state): State<Arc<AppState>>,
    Query(query): Query<HashMap<String, String>>,
) -> ApiResult {
    let id = query.get("id").ok_or_else(|| bad("id is required"))?;
    if !safe_slug(id) {
        return Err(bad("invalid job id"));
    }
    let offset = query
        .get("offset")
        .and_then(|value| value.parse::<usize>().ok())
        .unwrap_or(0);
    let (status, exit_code, sanitized) = {
        let jobs = state.jobs.lock().unwrap();
        match jobs.get(id) {
            Some(job) => (
                job.status.clone(),
                job.exit_code,
                redact_text(&job.log, &state.secrets),
            ),
            // A restart loses the in-memory job; the redacted log on disk remains.
            None => match fs::read_to_string(job_log_path(&state.root, id)) {
                Ok(text) => ("detached".to_string(), None, text),
                Err(_) => return Err((StatusCode::NOT_FOUND, "no such job".to_string())),
            },
        }
    };
    let start = if offset <= sanitized.len() && sanitized.is_char_boundary(offset) {
        offset
    } else {
        0
    };
    Ok(Json(json!({
        "status": status,
        "exit_code": exit_code,
        "log": &sanitized[start..],
        "next": sanitized.len(),
    })))
}

async fn api_job_cancel(
    State(state): State<Arc<AppState>>,
    headers: HeaderMap,
    Json(body): Json<Value>,
) -> ApiResult {
    require_cockpit(&headers)?;
    let id = body
        .get("id")
        .and_then(|value| value.as_str())
        .ok_or_else(|| bad("id is required"))?;
    if !safe_slug(id) {
        return Err(bad("invalid job id"));
    }
    let pid = {
        let mut jobs = state.jobs.lock().unwrap();
        let job = jobs
            .get_mut(id)
            .ok_or_else(|| (StatusCode::NOT_FOUND, "no such job".to_string()))?;
        if job.status != "running" {
            return Err(bad(format!("job is already {}", job.status)));
        }
        job.status = "cancelled".to_string();
        job.log.push_str("[cancelled by operator]\n");
        job.pid
    };
    if let Some(pid) = pid {
        kill_process_tree(pid);
    }
    Ok(Json(json!({"ok": true, "id": id, "status": "cancelled"})))
}

async fn api_validate(
    State(state): State<Arc<AppState>>,
    headers: HeaderMap,
    Json(body): Json<Value>,
) -> ApiResult {
    require_cockpit(&headers)?;
    let series = body
        .get("series")
        .ok_or_else(|| bad("series is required"))?;
    let id = series
        .get("series_id")
        .and_then(|value| value.as_str())
        .ok_or_else(|| bad("series.series_id is required"))?;
    if !safe_slug(id) {
        return Err(bad("invalid series id"));
    }
    let path = pipeline_dir(&state.root)
        .join("series")
        .join(id)
        .join("series.json");
    let existing = read_json(&path)
        .ok_or_else(|| (StatusCode::NOT_FOUND, "series.json missing".to_string()))?;
    let merged = preserve_voice(series.clone(), &existing);
    let result = validate_series_value(&state.root, &merged)
        .await
        .map_err(server_error)?;
    Ok(Json(result))
}

async fn api_save(
    State(state): State<Arc<AppState>>,
    headers: HeaderMap,
    Json(body): Json<Value>,
) -> ApiResult {
    require_cockpit(&headers)?;
    let id = body
        .get("id")
        .and_then(|value| value.as_str())
        .ok_or_else(|| bad("id is required"))?;
    if !safe_slug(id) {
        return Err(bad("invalid series id"));
    }
    let series = body
        .get("series")
        .ok_or_else(|| bad("series is required"))?;
    if series.get("series_id").and_then(|value| value.as_str()) != Some(id) {
        return Err(bad("series.series_id must equal the selected id"));
    }
    let path = pipeline_dir(&state.root)
        .join("series")
        .join(id)
        .join("series.json");
    let existing = read_json(&path)
        .ok_or_else(|| (StatusCode::NOT_FOUND, "series.json missing".to_string()))?;
    // Optimistic concurrency: an editor that loaded a different revision must reload.
    if let Some(base) = body.get("base_sha256").and_then(|value| value.as_str()) {
        let current = run_probe(&state.root, "hash", Some(&path))
            .await
            .ok()
            .and_then(|value| value.get("sha256").cloned())
            .and_then(|value| value.as_str().map(str::to_string));
        if current.as_deref() != Some(base) {
            return Err((
                StatusCode::CONFLICT,
                "series.json changed on disk since it was loaded; reload before saving".to_string(),
            ));
        }
    }
    let merged = preserve_voice(series.clone(), &existing);
    let check = validate_series_value(&state.root, &merged)
        .await
        .map_err(server_error)?;
    if check.get("ok") != Some(&Value::Bool(true)) {
        return Ok(Json(json!({"ok": false, "validation": check})));
    }
    let tmp = path.with_extension("json.tmp");
    fs::write(
        &tmp,
        serde_json::to_string_pretty(&merged).map_err(server_error)?,
    )
    .map_err(server_error)?;
    fs::rename(&tmp, &path).map_err(server_error)?;
    let saved_sha = run_probe(&state.root, "hash", Some(&path))
        .await
        .ok()
        .and_then(|value| value.get("sha256").cloned());
    Ok(Json(json!({
        "ok": true, "path": path.to_string_lossy(), "validation": check,
        "series_sha256": saved_sha,
    })))
}

async fn api_run(
    State(state): State<Arc<AppState>>,
    headers: HeaderMap,
    Json(body): Json<Value>,
) -> ApiResult {
    require_cockpit(&headers)?;
    let id = body
        .get("id")
        .and_then(|value| value.as_str())
        .ok_or_else(|| bad("id is required"))?;
    if !safe_slug(id) {
        return Err(bad("invalid series id"));
    }
    let mode = body
        .get("mode")
        .and_then(|value| value.as_str())
        .ok_or_else(|| bad("mode is required"))?;
    let series_path = format!("series/{id}/series.json");
    let series = read_json(&pipeline_dir(&state.root).join(&series_path))
        .ok_or_else(|| (StatusCode::NOT_FOUND, "series.json missing".to_string()))?;
    let series_run = series
        .get("run_id")
        .and_then(|value| value.as_str())
        .unwrap_or("run");
    let requested_run = body.get("run").and_then(|value| value.as_str());
    if let Some(run) = requested_run {
        if !safe_slug(run) {
            return Err(bad("invalid run id"));
        }
    }
    let run_id = if mode == "render" {
        series_run
    } else {
        requested_run.unwrap_or(series_run)
    };
    let out = format!("runs/{id}/{run_id}");
    safe_run_path(&pipeline_dir(&state.root), &out, id).map_err(bad)?;
    let provider = match body.get("provider").and_then(|value| value.as_str()) {
        None | Some("janction") => "janction",
        Some("sculta") => "sculta",
        Some("threejs") => "threejs",
        Some(_) => return Err(bad("provider must be janction, sculta or threejs")),
    };
    let mut args = vec!["short_pipeline.py".to_string()];
    let mut effective_budget: Option<f64> = None;
    match mode {
        "render" => {
            let typed = body
                .get("budget")
                .and_then(|value| value.as_f64())
                .unwrap_or(0.0);
            if !typed.is_finite() || typed <= 0.0 {
                return Err(bad("budget must be a positive number"));
            }
            // The CLI approves min(series budget, typed); show the same number.
            let series_budget = series
                .get("budget_usd")
                .and_then(|value| value.as_f64())
                .unwrap_or(typed);
            let effective = typed.min(series_budget);
            effective_budget = Some(effective);
            args.extend([
                "render".to_string(),
                "--series".to_string(),
                series_path,
                "--out".to_string(),
                out.clone(),
                "--approve-budget".to_string(),
                format!("{effective}"),
                "--previz-provider".to_string(),
                provider.to_string(),
            ]);
        }
        "resume" => args.extend(["resume".to_string(), "--run".to_string(), out.clone()]),
        "check" => args.extend(["check".to_string(), "--run".to_string(), out.clone()]),
        _ => return Err(bad("mode must be render, resume, or check")),
    }
    let job = start_job(&state, mode, args.clone());
    Ok(Json(json!({
        "job": job, "mode": mode, "out": out, "command": args,
        "effective_budget": effective_budget,
    })))
}

fn now_nanos() -> u128 {
    SystemTime::now()
        .duration_since(UNIX_EPOCH)
        .map(|value| value.as_nanos())
        .unwrap_or(0)
}

/// Render jobs may legitimately run for hours; past this they are killed.
fn job_timeout() -> Duration {
    std::env::var("COCKPIT_JOB_TIMEOUT_SECS")
        .ok()
        .and_then(|value| value.parse::<u64>().ok())
        .map(Duration::from_secs)
        .unwrap_or(Duration::from_secs(4 * 60 * 60))
}

fn job_log_path(root: &Path, id: &str) -> PathBuf {
    root.join("dashboard")
        .join(".jobs")
        .join(format!("{id}.log"))
}

fn start_job(state: &Arc<AppState>, label: &str, args: Vec<String>) -> String {
    let id = format!("{:x}-{:x}", now_nanos(), std::process::id());
    let log_path = job_log_path(&state.root, &id);
    let _ = fs::create_dir_all(log_path.parent().unwrap());
    let _ = fs::write(&log_path, format!("[{label}] {}\n", args.join(" ")));
    state.jobs.lock().unwrap().insert(
        id.clone(),
        Job {
            status: "running".to_string(),
            exit_code: None,
            log: format!("[{label}] {}\n", args.join(" ")),
            pid: None,
        },
    );
    let jobs = state.jobs.clone();
    let root = state.root.clone();
    let secrets = state.secrets.clone();
    let job_id = id.clone();
    std::thread::spawn(move || {
        let mut command = python_command();
        let spawned = command
            .args(&args)
            .current_dir(pipeline_dir(&root))
            .stdout(Stdio::piped())
            .stderr(Stdio::piped())
            .spawn();
        match spawned {
            Ok(mut child) => {
                let pid = child.id();
                if let Some(job) = jobs.lock().unwrap().get_mut(&job_id) {
                    job.pid = Some(pid);
                }
                {
                    // Watchdog: a hung render must not hold the run lock forever.
                    let jobs = jobs.clone();
                    let job_id = job_id.clone();
                    let timeout = job_timeout();
                    std::thread::spawn(move || {
                        let deadline = std::time::Instant::now() + timeout;
                        loop {
                            std::thread::sleep(Duration::from_secs(5));
                            let running = jobs
                                .lock()
                                .unwrap()
                                .get(&job_id)
                                .map(|job| job.status == "running")
                                .unwrap_or(false);
                            if !running {
                                return;
                            }
                            if std::time::Instant::now() >= deadline {
                                kill_process_tree(pid);
                                if let Some(job) = jobs.lock().unwrap().get_mut(&job_id) {
                                    job.status = "failed".to_string();
                                    job.log.push_str(&format!(
                                        "[timeout] killed after {}s\n",
                                        timeout.as_secs()
                                    ));
                                }
                                return;
                            }
                        }
                    });
                }
                let mut readers = Vec::new();
                if let Some(stdout) = child.stdout.take() {
                    let jobs = jobs.clone();
                    let job_id = job_id.clone();
                    let log = log_path.clone();
                    let secrets = secrets.clone();
                    readers.push(std::thread::spawn(move || {
                        append_lines(stdout, jobs, job_id, None, log, secrets)
                    }));
                }
                if let Some(stderr) = child.stderr.take() {
                    let jobs = jobs.clone();
                    let job_id = job_id.clone();
                    let log = log_path.clone();
                    let secrets = secrets.clone();
                    readers.push(std::thread::spawn(move || {
                        append_lines(stderr, jobs, job_id, Some("[stderr] "), log, secrets)
                    }));
                }
                for reader in readers {
                    let _ = reader.join();
                }
                let code = child
                    .wait()
                    .ok()
                    .and_then(|status| status.code())
                    .map(i64::from);
                let mut jobs = jobs.lock().unwrap();
                if let Some(job) = jobs.get_mut(&job_id) {
                    job.exit_code = code;
                    if job.status == "running" {
                        job.status = if code == Some(0) {
                            "succeeded"
                        } else {
                            "failed"
                        }
                        .to_string();
                    }
                    job.log.push_str(&format!(
                        "[exit {}]\n",
                        code.map(|value| value.to_string())
                            .unwrap_or_else(|| "signal".to_string())
                    ));
                }
            }
            Err(error) => {
                let mut jobs = jobs.lock().unwrap();
                if let Some(job) = jobs.get_mut(&job_id) {
                    job.status = "failed".to_string();
                    job.log.push_str(&format!("[spawn failed] {error}\n"));
                }
            }
        }
    });
    id
}

fn append_lines(
    stream: impl Read,
    jobs: Arc<Mutex<HashMap<String, Job>>>,
    job_id: String,
    prefix: Option<&'static str>,
    log_path: PathBuf,
    secrets: Vec<String>,
) {
    for line in BufReader::new(stream).lines() {
        let Ok(line) = line else { break };
        let line = format!("{}{}", prefix.unwrap_or(""), line);
        {
            let mut jobs = jobs.lock().unwrap();
            if let Some(job) = jobs.get_mut(&job_id) {
                job.log.push_str(&line);
                job.log.push('\n');
            }
        }
        let safe = redact_text(&line, &secrets);
        if let Ok(mut file) = fs::OpenOptions::new()
            .create(true)
            .append(true)
            .open(&log_path)
        {
            use std::io::Write;
            let _ = writeln!(file, "{safe}");
        }
    }
}

#[tokio::main]
async fn main() {
    let mut args = std::env::args().skip(1);
    let root = match (args.next().as_deref(), args.next()) {
        (Some("--root"), Some(path)) => PathBuf::from(path),
        _ => PathBuf::from(env!("CARGO_MANIFEST_DIR"))
            .parent()
            .expect("dashboard lives in the repository")
            .to_path_buf(),
    };
    let port: u16 = std::env::var("COCKPIT_PORT")
        .ok()
        .and_then(|value| value.parse().ok())
        .unwrap_or(8787);
    let root = fs::canonicalize(&root).unwrap_or(root);
    let secrets = load_secrets(&root);
    let state = Arc::new(AppState {
        root,
        port,
        secrets,
        jobs: Arc::new(Mutex::new(HashMap::new())),
    });
    let app = Router::new()
        .route("/", get(index))
        .route("/api/state", get(api_state))
        .route("/api/series", get(api_series))
        .route("/api/plan", get(api_plan))
        .route("/api/preflight", get(api_preflight))
        .route("/api/prices", get(api_prices))
        .route("/api/plan-doc", get(api_plan_doc))
        .route("/api/run-state", get(api_run_state))
        .route("/api/assembly", get(api_assembly))
        .route("/api/captions", get(api_captions))
        .route("/api/timeline", get(api_timeline))
        .route("/api/cost", get(api_cost))
        .route("/api/v2/timeline", get(api_v2_timeline))
        .route("/api/v2/action", post(api_v2_action))
        .route("/api/v2/media", get(api_v2_media))
        .route("/api/job", get(api_job))
        .route("/api/job/cancel", post(api_job_cancel))
        .route("/api/validate", post(api_validate))
        .route("/api/save", post(api_save))
        .route("/api/run", post(api_run))
        .with_state(state.clone())
        .layer(middleware::from_fn_with_state(state, guard_requests));
    let listener = tokio::net::TcpListener::bind(("127.0.0.1", port))
        .await
        .expect("bind 127.0.0.1");
    println!("pipeline cockpit on http://127.0.0.1:{port}");
    axum::serve(listener, app).await.expect("server");
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn duration_table_matches_the_python_contract() {
        let table = [(1u64, 19.0), (6, 94.0), (12, 184.0), (32, 484.0)];
        for (segments, seconds) in table {
            assert!((duration_seconds(segments) - seconds).abs() < 1e-9);
        }
    }

    #[test]
    fn slug_rejects_traversal_and_separators() {
        assert!(safe_slug("business-collapse-short-001"));
        for bad in ["..", "a/b", "a\\b", "", ".hidden", "a..b/"] {
            assert!(!safe_slug(bad), "{bad} should be rejected");
        }
    }

    #[test]
    fn slug_rejects_windows_reserved_names() {
        for bad in ["CON", "nul", "Com1", "LPT9", "AUX.json"] {
            assert!(!safe_slug(bad), "{bad} should be rejected");
        }
        assert!(safe_slug("console"));
    }

    #[test]
    fn run_path_must_match_the_series_and_stay_under_runs() {
        let root = Path::new("C:/repo");
        assert!(safe_run_path(root, "runs/demo/2026-12-06-a", "demo").is_ok());
        for bad in [
            "runs/other/2026-12-06-a",
            "C:/tmp/run",
            "runs/demo/../escape",
            "runs/demo",
            "runs/demo/run/extra",
        ] {
            assert!(
                safe_run_path(root, bad, "demo").is_err(),
                "{bad} should be rejected"
            );
        }
    }

    #[test]
    fn docs_are_an_allowlist() {
        assert!(DOC_ALLOWLIST.contains(&"PLAN-SHORT.md"));
        assert!(!DOC_ALLOWLIST.contains(&"../.env"));
        assert!(!DOC_ALLOWLIST.contains(&"pipelines/blender_kie/series/x/series.json"));
    }

    #[test]
    fn voice_id_is_redacted_on_read_and_preserved_on_write() {
        let series = json!({"voice": {"voice_id": "real-id", "model_id": "m"}, "segments": []});
        let redacted = redact_series(&series);
        assert_eq!(redacted["voice"]["voice_id"], "REDACTED");
        let merged = preserve_voice(redacted, &series);
        assert_eq!(merged["voice"]["voice_id"], "real-id");

        // A placeholder on disk must reappear for validation, never the sentinel.
        let placeholder = json!({"voice": {"voice_id": "REPLACE_ME"}});
        let merged = preserve_voice(redact_series(&placeholder), &placeholder);
        assert_eq!(merged["voice"]["voice_id"], "REPLACE_ME");
    }

    #[test]
    fn artifact_counting_matches_prefix_and_suffix() {
        let dir = std::env::temp_dir().join(format!("cockpit-count-{}", now_nanos()));
        fs::create_dir_all(&dir).unwrap();
        fs::write(dir.join("previz_01.mp4"), b"x").unwrap();
        fs::write(dir.join("previz_02.mp4"), b"x").unwrap();
        fs::write(dir.join("scene_01.py"), b"x").unwrap();
        assert_eq!(count_artifacts(&dir, "previz_", ".mp4"), 2);
        assert_eq!(count_artifacts(&dir, "voice_", ".mp3"), 0);
        let _ = fs::remove_dir_all(&dir);
    }

    #[test]
    fn timed_out_command_kills_the_tree_and_returns() {
        let start = std::time::Instant::now();
        let args = vec![
            "-c".to_string(),
            "import subprocess, sys, time; subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(30)']); time.sleep(30)".to_string(),
        ];
        let result = run_with_timeout(std::env::temp_dir(), &args, Duration::from_secs(1));
        assert!(result.is_err());
        assert!(start.elapsed() < Duration::from_secs(5));
    }

    #[test]
    fn parent_exit_with_lingering_descendant_is_bounded() {
        let start = std::time::Instant::now();
        let args = vec![
            "-c".to_string(),
            "import subprocess, sys; subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(30)'])".to_string(),
        ];
        // Windows Python startup (which spawns a second interpreter) measured at
        // 0.44-0.76s, occasionally over 1s. The drain is bounded at 2s per pipe, so a
        // passing run takes ~5s; the 30s descendant would blow 10s if the drain hung.
        let result = run_with_timeout(std::env::temp_dir(), &args, Duration::from_secs(3));
        assert!(result.unwrap().status.success());
        assert!(start.elapsed() < Duration::from_secs(10));
    }

    #[test]
    fn configured_credentials_are_loaded_and_redacted() {
        let dir = std::env::temp_dir().join(format!("cockpit-env-{}", now_nanos()));
        fs::create_dir_all(&dir).unwrap();
        fs::write(
            dir.join(".env"),
            "KIE_API_KEY='abc123secret'\nELEVENLABS_API_KEY= spaced-secret \n",
        )
        .unwrap();
        let secrets = load_secrets(&dir);
        let text = redact_text("bad abc123secret and spaced-secret", &secrets);
        assert!(!text.contains("abc123secret"));
        assert!(!text.contains("spaced-secret"));
        assert!(text.contains("REDACTED"));
        let _ = fs::remove_dir_all(&dir);
    }

    #[test]
    fn inherited_credentials_are_also_scrubbed() {
        let dir = std::env::temp_dir().join(format!("cockpit-env2-{}", now_nanos()));
        fs::create_dir_all(&dir).unwrap();
        std::env::set_var("KIE_API_KEY", "inherited-secret-42");
        let secrets = load_secrets(&dir);
        let text = redact_text("boom inherited-secret-42", &secrets);
        std::env::remove_var("KIE_API_KEY");
        assert!(!text.contains("inherited-secret-42"));
        assert!(text.contains("REDACTED"));
        let _ = fs::remove_dir_all(&dir);
    }

    #[test]
    fn voice_ids_are_stripped_from_error_text() {
        let text = "402 for url https://api.elevenlabs.io/v1/text-to-speech/abc123XYZ/?x=1 failed";
        let redacted = redact_voice_urls(text);
        assert!(!redacted.contains("abc123XYZ"));
        assert!(redacted.contains("text-to-speech/REDACTED"));
        assert!(redacted.contains("failed"));
    }

    #[test]
    fn host_and_origin_checks_reject_rebinding() {
        assert!(trusted_host("127.0.0.1:8791", 8791));
        assert!(trusted_host("localhost:8791", 8791));
        assert!(!trusted_host("evil.example:8791", 8791));
        assert!(!trusted_host("127.0.0.1:9999", 8791));
        assert!(trusted_origin("http://127.0.0.1:8791", 8791));
        assert!(!trusted_origin("http://evil.example", 8791));
        assert!(!trusted_origin("null", 8791));
    }

    #[test]
    fn v2_verbs_are_an_allowlist_and_args_are_explicit() {
        let run = Path::new("C:/repo/pipelines/blender_kie/runs/demo/r1");
        let ir = Path::new("C:/repo/pipelines/blender_kie/series/demo/cinematic.ir.json");
        assert!(v2_args("shell", run, ir, &json!({})).is_err());
        let body = json!({"shot": "s01", "reviewer": "me", "verdict": "APPROVED"});
        let args = v2_args("approve-shot", run, ir, &body).unwrap();
        assert_eq!(args[0], "v2_cli.py");
        assert!(args.contains(&"--verdict".to_string()));
        assert!(v2_args("promote", run, ir, &json!({"shot": "s01"})).is_err());
    }

    #[test]
    fn media_paths_must_stay_inside_the_run() {
        let run = Path::new("C:/repo/pipelines/blender_kie/runs/demo/r1");
        assert!(safe_run_file(run, "../escape.mp4").is_err());
        assert!(safe_run_file(run, "C:/tmp/x.mp4").is_err());
        assert_eq!(
            safe_run_file(run, "shots/s01/candidate.mp4").unwrap(),
            run.join("shots").join("s01").join("candidate.mp4")
        );
    }

    #[test]
    fn post_requests_require_the_cockpit_header() {
        let mut headers = HeaderMap::new();
        assert!(require_cockpit(&headers).is_err());
        headers.insert("x-cockpit", "1".parse().unwrap());
        assert!(require_cockpit(&headers).is_ok());
    }

    fn temp_root(tag: &str) -> PathBuf {
        let root = std::env::temp_dir().join(format!("cockpit-{tag}-{}", now_nanos()));
        fs::create_dir_all(root.join("pipelines/blender_kie/runs/demo/r1")).unwrap();
        root
    }

    #[test]
    fn assembly_route_returns_null_when_absent() {
        let root = temp_root("assembly-absent");
        let value = assembly_view(&root, "demo", "r1").unwrap();
        assert_eq!(value, json!({"assembly": null}));
        // A run directory that was never created is also "no assembly", not an error.
        let value = assembly_view(&root, "demo", "ghost").unwrap();
        assert_eq!(value, json!({"assembly": null}));
        let _ = fs::remove_dir_all(&root);
    }

    #[test]
    fn assembly_route_parses_manifest_with_caption_metadata() {
        let root = temp_root("assembly-valid");
        let manifest = json!({
            "fps": 24,
            "card_frames": 24,
            "total_frames": 360,
            "total_seconds": 15.0,
            "segments": [
                {"ordinal": 1, "shot_id": "s01", "frames": 120},
                {"ordinal": 2, "shot_id": "s02", "frames": 192}
            ],
            "captions": {
                "cue_count": 3,
                "srt_sha256": "srt-hash",
                "ass_sha256": "ass-hash",
                "captioned_sha256": "captioned-hash"
            }
        });
        fs::write(
            root.join("pipelines/blender_kie/runs/demo/r1/assembly.json"),
            serde_json::to_string(&manifest).unwrap(),
        )
        .unwrap();
        let value = assembly_view(&root, "demo", "r1").unwrap();
        let assembly = &value["assembly"];
        assert_eq!(assembly["fps"], json!(24));
        assert_eq!(assembly["total_frames"], json!(360));
        assert_eq!(assembly["total_seconds"], json!(15.0));
        assert_eq!(assembly["segment_count"], json!(2));
        assert_eq!(assembly["segments"][0]["shot_id"], json!("s01"));
        assert_eq!(assembly["segments"][0]["frames"], json!(120));
        assert_eq!(assembly["segments"][1]["shot_id"], json!("s02"));
        assert_eq!(assembly["captions"]["cue_count"], json!(3));
        assert_eq!(assembly["captions"]["srt_sha256"], json!("srt-hash"));
        assert_eq!(assembly["captions"]["ass_sha256"], json!("ass-hash"));
        assert_eq!(
            assembly["captions"]["captioned_sha256"],
            json!("captioned-hash")
        );
        let _ = fs::remove_dir_all(&root);
    }

    #[test]
    fn assembly_route_rejects_traversal_and_symlinks() {
        let root = temp_root("assembly-escape");
        for (id, run) in [("demo", "../escape"), ("../demo", "r1"), ("demo", "r1/extra")] {
            let error = assembly_view(&root, id, run).unwrap_err();
            assert_eq!(error.0, StatusCode::BAD_REQUEST, "{id}/{run} must be refused");
        }

        // A run directory symlinked out of the repository must be refused, not read.
        let outside = std::env::temp_dir().join(format!("cockpit-outside-{}", now_nanos()));
        fs::create_dir_all(&outside).unwrap();
        fs::write(outside.join("assembly.json"), "{}").unwrap();
        let link = root.join("pipelines/blender_kie/runs/demo/escape");
        #[cfg(windows)]
        let created = {
            let symlinked = std::os::windows::fs::symlink_dir(&outside, &link).is_ok();
            // Developer Mode is not always on; a junction needs no privilege but still
            // canonicalizes out of the root, exercising the same confinement guard.
            // cmd.exe reads forward slashes as switches, so normalize before passing.
            let win = |path: &Path| path.to_string_lossy().replace('/', "\\");
            symlinked
                || Command::new("cmd")
                    .args(["/C", "mklink", "/J"])
                    .arg(win(&link))
                    .arg(win(&outside))
                    .output()
                    .map(|out| out.status.success())
                    .unwrap_or(false)
        };
        #[cfg(not(windows))]
        let created = std::os::unix::fs::symlink(&outside, &link).is_ok();
        if created {
            let error = assembly_view(&root, "demo", "escape").unwrap_err();
            assert_eq!(error.0, StatusCode::BAD_REQUEST);
        } else {
            // The lexical traversal checks above still cover the guard.
            eprintln!("symlink/junction creation unavailable; skipped escape check");
        }
        let _ = fs::remove_dir_all(&root);
        let _ = fs::remove_dir_all(&outside);
    }

    #[test]
    fn assembly_route_reports_malformed_json_without_panicking() {
        let root = temp_root("assembly-bad");
        fs::write(
            root.join("pipelines/blender_kie/runs/demo/r1/assembly.json"),
            "{not json",
        )
        .unwrap();
        let error = assembly_view(&root, "demo", "r1").unwrap_err();
        assert_eq!(error.0, StatusCode::INTERNAL_SERVER_ERROR);
        assert!(
            error.1.contains("not valid JSON"),
            "unexpected message: {}",
            error.1
        );
        let _ = fs::remove_dir_all(&root);
    }

    #[test]
    fn sha256_matches_known_vectors() {
        assert_eq!(
            sha256_hex(b""),
            "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
        );
        assert_eq!(
            sha256_hex(b"abc"),
            "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
        );
    }

    #[test]
    fn captions_route_returns_null_when_absent() {
        let root = temp_root("captions-absent");
        assert_eq!(
            captions_view(&root, "demo", "r1").unwrap(),
            json!({"captions": null})
        );
        // A run that was never created is also "no captions", not an error.
        assert_eq!(
            captions_view(&root, "demo", "ghost").unwrap(),
            json!({"captions": null})
        );
        let _ = fs::remove_dir_all(&root);
    }

    #[test]
    fn captions_route_returns_text_and_cue_count() {
        let root = temp_root("captions-valid");
        let run = root.join("pipelines/blender_kie/runs/demo/r1");
        let srt = "1\n00:00:01,000 --> 00:00:03,000\nhello\n\n2\n00:00:03,500 --> 00:00:05,000\nworld\n";
        let ass = "[Events]\nDialogue: 0,0:00:01.00,0:00:03.00,Default,,0,0,0,,hello\n";
        fs::write(run.join("captions.srt"), srt).unwrap();
        fs::write(run.join("captions.ass"), ass).unwrap();
        let value = captions_view(&root, "demo", "r1").unwrap();
        assert_eq!(value["captions"]["cue_count"], json!(2));
        assert_eq!(value["captions"]["srt"], json!(srt));
        assert_eq!(value["captions"]["ass"], json!(ass));

        // SRT only: still returned, with ass present as null.
        fs::remove_file(run.join("captions.ass")).unwrap();
        let value = captions_view(&root, "demo", "r1").unwrap();
        assert_eq!(value["captions"]["cue_count"], json!(2));
        assert_eq!(value["captions"]["ass"], Value::Null);
        let _ = fs::remove_dir_all(&root);
    }

    #[test]
    fn captions_route_rejects_traversal_and_symlinks() {
        let root = temp_root("captions-escape");
        for (id, run) in [("demo", "../escape"), ("../demo", "r1"), ("demo", "r1/extra")] {
            let error = captions_view(&root, id, run).unwrap_err();
            assert_eq!(error.0, StatusCode::BAD_REQUEST, "{id}/{run} must be refused");
        }

        // A caption file symlinked out of the run must be refused, not read.
        let outside = std::env::temp_dir().join(format!("cockpit-caption-outside-{}", now_nanos()));
        fs::create_dir_all(&outside).unwrap();
        let target = outside.join("captions.srt");
        fs::write(&target, "1\n00:00:01,000 --> 00:00:02,000\nx\n").unwrap();
        let link = root.join("pipelines/blender_kie/runs/demo/r1/captions.srt");
        #[cfg(windows)]
        let created = {
            // A junction needs no privilege and is still refused, so the guard is
            // exercised on hosts where file symlinks require Developer Mode.
            let symlinked = std::os::windows::fs::symlink_file(&target, &link).is_ok();
            let win = |path: &Path| path.to_string_lossy().replace('/', "\\");
            symlinked
                || Command::new("cmd")
                    .args(["/C", "mklink", "/J"])
                    .arg(win(&link))
                    .arg(win(&outside))
                    .output()
                    .map(|out| out.status.success())
                    .unwrap_or(false)
        };
        #[cfg(not(windows))]
        let created = std::os::unix::fs::symlink(&target, &link).is_ok();
        if created {
            let error = captions_view(&root, "demo", "r1").unwrap_err();
            assert_eq!(error.0, StatusCode::BAD_REQUEST);
        } else {
            // File symlinks need Developer Mode on Windows; traversal checks still apply.
            eprintln!("caption symlink creation unavailable; skipped symlink check");
        }
        let _ = fs::remove_dir_all(&root);
        let _ = fs::remove_dir_all(&outside);
    }

    #[test]
    fn captions_route_rejects_oversized_file() {
        let root = temp_root("captions-large");
        let run = root.join("pipelines/blender_kie/runs/demo/r1");
        fs::write(run.join("captions.srt"), vec![b'.'; (CAPTION_LIMIT + 1) as usize]).unwrap();
        let error = captions_view(&root, "demo", "r1").unwrap_err();
        assert_eq!(error.0, StatusCode::PAYLOAD_TOO_LARGE);
        assert!(
            error.1.contains("exceeds"),
            "unexpected message: {}",
            error.1
        );
        let _ = fs::remove_dir_all(&root);
    }

    #[test]
    fn provenance_streams_large_file_and_matches_known_digest() {
        let root = temp_root("provenance-large");
        let run = root.join("pipelines/blender_kie/runs/demo/r1");
        // NIST vector: one million 'a' bytes, read in 64 KiB chunks (never held whole).
        fs::write(run.join("series.snapshot.json"), vec![b'a'; 1_000_000]).unwrap();
        assert_eq!(
            hash_run_file(&run, "series.snapshot.json").unwrap(),
            json!("cdc76e5c9914fb9281a1c7e284d73e67f1809a48a497200e046d39ccc7112cd0")
        );
        let _ = fs::remove_dir_all(&root);
    }

    #[test]
    fn captions_cue_count_ignores_arrows_in_text() {
        assert_eq!(count_srt_cues("a --> b\n"), 0);
        let srt = "1\n00:00:01,000 --> 00:00:02,000\nuse a --> b here\n\n2\n00:00:03,000 --> 00:00:04,000\nok\n";
        assert_eq!(count_srt_cues(srt), 2);
        // ASS fallback still counts Dialogue lines.
        assert_eq!(
            count_ass_cues("Dialogue: 0,0:00:01.00,0:00:02.00,Default,,0,0,0,,a --> b\n"),
            1
        );
    }

    #[test]
    fn assembly_route_reports_provenance_hashes() {
        let root = temp_root("assembly-provenance");
        let run = root.join("pipelines/blender_kie/runs/demo/r1");
        fs::write(run.join("assembly.json"), "{}").unwrap();
        fs::write(run.join("approval_v2.json"), "abc").unwrap();
        fs::write(run.join("series.snapshot.json"), "").unwrap();
        fs::write(run.join("captions.srt"), "abc").unwrap();
        let value = assembly_view(&root, "demo", "r1").unwrap();
        assert_eq!(
            value["provenance"]["approval_v2_sha256"],
            json!("ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")
        );
        assert_eq!(
            value["provenance"]["series_snapshot_sha256"],
            json!("e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855")
        );
        assert_eq!(
            value["provenance"]["captions_srt_sha256"],
            json!("ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")
        );
        assert_eq!(value["provenance"]["captions_ass_sha256"], Value::Null);
        let _ = fs::remove_dir_all(&root);
    }

    #[test]
    fn timeline_route_computes_cumulative_intervals_from_card_offset() {
        let root = temp_root("timeline-valid");
        let manifest = json!({
            "fps": 24,
            "card_frames": 24,
            "total_frames": 360,
            "segments": [
                {"ordinal": 1, "shot_id": "s01", "frames": 120},
                {"ordinal": 2, "shot_id": "s02", "frames": 192}
            ]
        });
        fs::write(
            root.join("pipelines/blender_kie/runs/demo/r1/assembly.json"),
            serde_json::to_string(&manifest).unwrap(),
        )
        .unwrap();
        let value = timeline_view(&root, "demo", "r1").unwrap();
        let timeline = &value["timeline"];
        assert_eq!(timeline["origin"], json!("card_offset"));
        assert_eq!(timeline["fps"], json!(24));
        assert_eq!(timeline["segments"][0]["ordinal"], json!(1));
        assert_eq!(timeline["segments"][0]["shot_id"], json!("s01"));
        assert_eq!(timeline["segments"][0]["start_frame"], json!(24));
        assert_eq!(timeline["segments"][0]["end_frame"], json!(144));
        assert_eq!(timeline["segments"][0]["start_seconds"], json!(1.0));
        assert_eq!(timeline["segments"][0]["end_seconds"], json!(6.0));
        assert_eq!(timeline["segments"][1]["start_frame"], json!(144));
        assert_eq!(timeline["segments"][1]["end_frame"], json!(336));
        assert_eq!(timeline["segments"][1]["start_seconds"], json!(6.0));
        assert_eq!(timeline["segments"][1]["end_seconds"], json!(14.0));
        assert_eq!(timeline["captions"], Value::Null);
        let _ = fs::remove_dir_all(&root);
    }

    #[test]
    fn timeline_route_starts_at_zero_without_card_frames() {
        let root = temp_root("timeline-zero");
        let manifest = json!({
            "fps": 25,
            "segments": [{"ordinal": 1, "shot_id": "s01", "frames": 50}]
        });
        fs::write(
            root.join("pipelines/blender_kie/runs/demo/r1/assembly.json"),
            serde_json::to_string(&manifest).unwrap(),
        )
        .unwrap();
        let value = timeline_view(&root, "demo", "r1").unwrap();
        assert_eq!(value["timeline"]["origin"], json!("zero"));
        assert_eq!(value["timeline"]["segments"][0]["start_frame"], json!(0));
        assert_eq!(value["timeline"]["segments"][0]["end_frame"], json!(50));
        assert_eq!(
            value["timeline"]["segments"][0]["start_seconds"],
            json!(0.0)
        );
        assert_eq!(value["timeline"]["segments"][0]["end_seconds"], json!(2.0));
        let _ = fs::remove_dir_all(&root);
    }

    #[test]
    fn timeline_route_parses_caption_cue_spans() {
        let root = temp_root("timeline-captions");
        let srt =
            "1\n00:00:01,000 --> 00:00:03,000\nhello\n\n2\n00:00:03,500 --> 00:00:05,250\nworld\n";
        fs::write(
            root.join("pipelines/blender_kie/runs/demo/r1/captions.srt"),
            srt,
        )
        .unwrap();
        let value = timeline_view(&root, "demo", "r1").unwrap();
        let timeline = &value["timeline"];
        assert_eq!(timeline["segments"], json!([]));
        assert_eq!(timeline["origin"], json!("zero"));
        assert_eq!(timeline["fps"], Value::Null);
        assert_eq!(timeline["captions"][0]["index"], json!(1));
        assert_eq!(timeline["captions"][0]["start_seconds"], json!(1.0));
        assert_eq!(timeline["captions"][0]["end_seconds"], json!(3.0));
        assert_eq!(timeline["captions"][1]["index"], json!(2));
        assert_eq!(timeline["captions"][1]["start_seconds"], json!(3.5));
        assert_eq!(timeline["captions"][1]["end_seconds"], json!(5.25));
        let _ = fs::remove_dir_all(&root);
    }

    #[test]
    fn timeline_and_cost_return_null_when_absent() {
        let root = temp_root("surfaces-absent");
        assert_eq!(
            timeline_view(&root, "demo", "r1").unwrap(),
            json!({"timeline": null})
        );
        assert_eq!(
            cost_view(&root, "demo", "r1", &[]).unwrap(),
            json!({"cost": null})
        );
        // A run directory that was never created is also "no data", not an error.
        assert_eq!(
            timeline_view(&root, "demo", "ghost").unwrap(),
            json!({"timeline": null})
        );
        assert_eq!(
            cost_view(&root, "demo", "ghost", &[]).unwrap(),
            json!({"cost": null})
        );
        let _ = fs::remove_dir_all(&root);
    }

    #[test]
    fn timeline_and_cost_reject_traversal() {
        let root = temp_root("surfaces-escape");
        for (id, run) in [
            ("demo", "../escape"),
            ("../demo", "r1"),
            ("demo", "r1/extra"),
        ] {
            assert_eq!(
                timeline_view(&root, id, run).unwrap_err().0,
                StatusCode::BAD_REQUEST,
                "{id}/{run} must be refused"
            );
            assert_eq!(
                cost_view(&root, id, run, &[]).unwrap_err().0,
                StatusCode::BAD_REQUEST,
                "{id}/{run} must be refused"
            );
        }
        let _ = fs::remove_dir_all(&root);
    }

    #[test]
    fn cost_route_projects_ledger_entries_and_totals_by_state() {
        let root = temp_root("cost-valid");
        let ledger = json!({"entries": [
            {"key": "kie:s01", "stage": "clips", "ordinal": 1, "state": "committed",
             "usd": 0.36, "actual_usd": 0.36, "provider_id": "kie", "note": "done"},
            {"key": "kie:s02", "stage": "clips", "ordinal": 2, "state": "committed",
             "usd": 0.12},
            {"key": "tts:s01", "stage": "voice", "ordinal": 1, "state": "intent",
             "usd": 0.5, "actual_usd": null}
        ]});
        fs::write(
            root.join("pipelines/blender_kie/runs/demo/r1/ledger.json"),
            serde_json::to_string(&ledger).unwrap(),
        )
        .unwrap();
        let value = cost_view(&root, "demo", "r1", &[]).unwrap();
        let cost = &value["cost"];
        assert_eq!(cost["entries"][0]["key"], json!("kie:s01"));
        assert_eq!(cost["entries"][0]["state"], json!("committed"));
        assert_eq!(cost["entries"][0]["kind"], json!("clips"));
        assert_eq!(cost["entries"][0]["ordinal"], json!(1));
        assert_eq!(cost["entries"][0]["amount_usd"], json!(0.36));
        assert_eq!(cost["entries"][1]["amount_usd"], json!(0.12));
        assert_eq!(cost["entries"][2]["amount_usd"], json!(0.5));
        assert!(cost["entries"][0].get("provider_id").is_none());
        assert!(cost["entries"][0].get("note").is_none());
        let committed = cost["totals_by_state"]["committed"].as_f64().unwrap();
        assert!((committed - 0.48).abs() < 1e-9);
        assert_eq!(cost["totals_by_state"]["intent"], json!(0.5));
        let _ = fs::remove_dir_all(&root);
    }

    #[test]
    fn cost_route_does_not_echo_secret_like_fields() {
        let root = temp_root("cost-secrets");
        let ledger = json!({"entries": [{
            "key": "kie:s01", "state": "committed", "usd": 0.36,
            "api_key": "SEKRET-abc", "payload": {"token": "SEKRET-abc"},
            "note": "SEKRET-abc"
        }]});
        fs::write(
            root.join("pipelines/blender_kie/runs/demo/r1/ledger.json"),
            serde_json::to_string(&ledger).unwrap(),
        )
        .unwrap();
        let value = cost_view(&root, "demo", "r1", &["SEKRET-abc".to_string()]).unwrap();
        let text = value.to_string();
        assert!(!text.contains("SEKRET-abc"), "secret echoed: {text}");
        assert!(!text.contains("api_key"));
        assert!(!text.contains("payload"));
        assert_eq!(value["cost"]["entries"][0]["key"], json!("kie:s01"));
        let _ = fs::remove_dir_all(&root);
    }

    #[test]
    fn surfaces_report_malformed_json_without_panicking() {
        let root = temp_root("surfaces-bad");
        let run = root.join("pipelines/blender_kie/runs/demo/r1");
        fs::write(run.join("assembly.json"), "{not json").unwrap();
        let error = timeline_view(&root, "demo", "r1").unwrap_err();
        assert_eq!(error.0, StatusCode::INTERNAL_SERVER_ERROR);
        assert!(
            error.1.contains("not valid JSON"),
            "unexpected: {}",
            error.1
        );

        fs::write(run.join("ledger.json"), "{not json").unwrap();
        let error = cost_view(&root, "demo", "r1", &[]).unwrap_err();
        assert_eq!(error.0, StatusCode::INTERNAL_SERVER_ERROR);
        assert!(
            error.1.contains("not valid JSON"),
            "unexpected: {}",
            error.1
        );
        let _ = fs::remove_dir_all(&root);
    }

    #[test]
    fn cost_route_rejects_oversized_ledger() {
        let root = temp_root("cost-large");
        fs::write(
            root.join("pipelines/blender_kie/runs/demo/r1/ledger.json"),
            vec![b'.'; (CAPTION_LIMIT + 1) as usize],
        )
        .unwrap();
        let error = cost_view(&root, "demo", "r1", &[]).unwrap_err();
        assert_eq!(error.0, StatusCode::PAYLOAD_TOO_LARGE);
        assert!(error.1.contains("exceeds"), "unexpected: {}", error.1);
        let _ = fs::remove_dir_all(&root);
    }

    #[test]
    fn run_state_projection_separates_rendered_accepted_and_reports_unknown() {
        let episode = json!({"shots": [
            {"shot_id": "s01", "start": 0, "end": 48},
            {"shot_id": "s02", "start": 48, "end": 96},
            {"shot_id": "s03", "start": 96, "end": 144}
        ]});
        let render_state = json!({
            "s01": {"cache_hit": true, "reviewed": true, "updated_at": "2026-12-18T10:00:00Z"},
            "s02": {"cache_hit": false, "updated_at": "2026-12-18T10:01:00Z"},
            "s03": {"status": "failed", "updated_at": "2026-12-18T10:02:00Z",
                    "error": "retry quoted <script>"}
        });
        let projected = project_run(Some(&episode), Some(&render_state), None, None, None);
        assert_eq!(projected["progress"]["rendered_count"], json!(2));
        assert_eq!(projected["progress"]["accepted_count"], json!(1));
        assert_eq!(projected["shots"][0]["state"], json!("reviewed"));
        assert_eq!(projected["shots"][1]["state"], json!("rendered"));
        assert_eq!(projected["shots"][2]["state"], json!("failed"));
        assert_eq!(projected["shots"][2]["start_frame"], json!(96));
        assert_eq!(projected["report"]["status"], json!("current"));
        assert_eq!(projected["report"]["last_update"], json!("2026-12-18T10:02:00Z"));
        assert_eq!(projected["report"]["remedy"], json!("retry quoted <script>"));
        let stale = json!({"stale": true, "s01": {"cache_hit": true,
                                                "updated_at": "2026-12-18T10:00:00Z"}});
        let stale_view = project_run(Some(&episode), Some(&stale), None, None, None);
        assert_eq!(stale_view["report"]["status"], json!("stale"));
        let no_timestamps = json!({"s01": {"cache_hit": true}});
        let unknown = project_run(Some(&episode), Some(&no_timestamps), None, None, None);
        assert_eq!(unknown["report"]["status"], json!("unknown"));
        let missing = project_run(Some(&episode), None, None, None, None);
        assert_eq!(missing["report"]["status"], json!("unknown"));
        assert_eq!(missing["progress"]["rendered_count"], json!(0));
        assert_eq!(missing["progress"]["accepted_count"], json!(0));
    }

    #[test]
    fn run_state_projection_maps_ledger_states_without_raw_logs() {
        let episode = json!({"shots": [
            {"shot_id": "s01", "start": 0, "end": 48},
            {"shot_id": "s02", "start": 48, "end": 96}
        ]});
        let ledger = json!({"entries": [
            {"ordinal": 1, "state": "intent", "note": "rendering"},
            {"ordinal": 2, "state": "unknown", "note": "check provider charge"}
        ]});
        let record = json!({"updated_at": "2026-12-18T11:00:00Z"});
        let projected = project_run(Some(&episode), None, Some(&ledger), Some(&record), None);
        assert_eq!(projected["shots"][0]["state"], json!("rendering"));
        assert_eq!(projected["shots"][1]["state"], json!("failed"));
        assert_eq!(projected["shots"][1]["remedy"], json!("check provider charge"));
        assert_eq!(projected["report"]["status"], json!("current"));
        for shot in projected["shots"].as_array().unwrap() {
            assert!(shot.get("log").is_none());
        }
    }

    #[test]
    fn run_state_projection_uses_ledger_timestamps_and_shot_approvals() {
        let episode = json!({"shots": [
            {"shot_id": "s01", "start": 0, "end": 48},
            {"shot_id": "s02", "start": 48, "end": 96}
        ]});
        let ledger = json!({"entries": [
            {"ordinal": 1, "stage": "kie", "state": "failed",
             "note": "retry payment check", "at": "2026-12-18T11:30:00Z"},
            {"ordinal": 2, "stage": "kie", "state": "committed",
             "at": "2026-12-18T12:00:00Z"}
        ]});
        let approvals = json!({
            "s01": {"shot_id": "s01", "verdict": "APPROVED",
                    "reviewer": "Q", "created_at": "2026-12-18T13:00:00Z"},
            "s02": {"shot_id": "s02", "verdict": "REVISE",
                    "note": "hand clipped", "created_at": "2026-12-18T13:05:00Z"}
        });
        let projected = project_run(Some(&episode), None, Some(&ledger), None, Some(&approvals));
        assert_eq!(projected["shots"][0]["state"], json!("reviewed"));
        assert_eq!(projected["shots"][0]["last_update"], json!("2026-12-18T13:00:00Z"));
        assert_eq!(projected["shots"][1]["state"], json!("rendered"));
        assert_eq!(projected["shots"][1]["remedy"], json!("hand clipped"));
        assert_eq!(projected["report"]["status"], json!("current"));
        assert_eq!(projected["report"]["last_update"], json!("2026-12-18T13:05:00Z"));
        assert_eq!(projected["report"]["remedy"], json!("hand clipped"));
        let ledger_only = project_run(Some(&episode), None, Some(&ledger), None, None);
        assert_eq!(ledger_only["report"]["status"], json!("current"));
        assert_eq!(ledger_only["report"]["last_update"], json!("2026-12-18T12:00:00Z"));
        assert_eq!(ledger_only["shots"][0]["state"], json!("failed"));
    }
}
