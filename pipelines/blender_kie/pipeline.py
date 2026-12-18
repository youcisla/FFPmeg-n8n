"""Cloud Blender previz plus KIE Seedance final render.

One command:
  1. build a bpy blockout script from a JSON spec
  2. render it on JANCTION's cloud Blender
  3. upload the playblast to KIE
  4. render a final clip with Seedance 2.5 using the playblast as motion reference
  5. download the result

No local Blender and no local video render. Keys come from the environment.
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

import provider_caps
from build_scene import build_scene_script, validate

KIE_API = "https://api.kie.ai/api/v1"
KIE_FILES = "https://kieai.redpandaai.co/api/file-stream-upload"
STYLE_SUFFIX = (
    " Stylized 3D clay render, consistent character design, soft studio lighting, "
    "vertical 9:16, no text, no logos, no real people."
)


class PaidExecutionDisabled(RuntimeError):
    """Live paid provider execution is disabled by the local-only $0 boundary."""


def refuse_paid_execution(scope="paid provider call"):
    raise PaidExecutionDisabled(
        f"{scope} refused: FFPmeg-n8n is local-only at $0; "
        "no paid provider calls are authorized"
    )


def compose_prompt(spec):
    parts = [spec["prompt"].strip()]

    def clause(label, value):
        value = (value or "").strip()
        if not value:
            return ""
        if value[-1] not in ".!?":
            value += "."
        return f"{label}: {value}"

    for label, field in (
        ("Action", "action"),
        ("Camera", "camera_detail"),
        ("Dialogue", "dialogue"),
        ("Sound", "sound"),
    ):
        text = clause(label, spec.get(field))
        if text:
            parts.append(text)
    negative = clause("Avoid", spec.get("negative_prompt"))
    if negative:
        parts.append(negative)
    return " ".join(parts)


def kie_payload(spec, video_url):
    validate(spec)
    kie = spec.get("kie") or {}
    duration = spec["duration_seconds"]
    # Compile-time check: a disabled model may still build a payload for offline inspection;
    # any spend path refuses it in provider_caps.quote().
    provider_caps.check_request(
        kie.get("model", "bytedance/seedance-2-5"), duration,
        ref_videos=1 if video_url else 0, ref_video_seconds=duration, for_spend=False)
    references = spec.get("references") or []
    images = [
        ref["url"]
        for ref in references
        if ref.get("kind", "image") == "image" and ref.get("url")
    ]
    audios = [
        ref["url"]
        for ref in references
        if ref.get("kind") == "audio" and ref.get("url")
    ]
    payload = {
        "model": kie.get("model", "bytedance/seedance-2-5"),
        "input": {
            "prompt": compose_prompt(spec) + STYLE_SUFFIX,
            "reference_video_urls": [video_url],
            "duration": duration,
            "resolution": kie.get("resolution", "720p"),
            "aspect_ratio": kie.get("aspect_ratio", "9:16"),
            "generate_audio": bool(kie.get("generate_audio", True)),
        },
    }
    if images:
        payload["input"]["reference_image_urls"] = images
    if audios:
        payload["input"]["reference_audio_urls"] = audios
    return payload


def janction_bin():
    """Full path so Windows can run the .cmd shim; subprocess lacks PATHEXT."""
    return shutil.which("janction-render") or "janction-render"


def render_command(scene_path, spec, out_dir, max_yen, test=False):
    frames = spec["duration_seconds"] * spec["fps"]
    width, height = spec["resolution"]
    command = [
        janction_bin(), "render", str(scene_path),
        "--frames", f"1-{frames}",
        "--size", f"{width}x{height}",
        "--fps", str(spec["fps"]),
        "--engine", "eevee",
        "--output", "mp4",
        "--max-yen", str(max_yen),
    ]
    if test:
        command += ["--test", "--test-spread"]
    command += ["--wait", "--out", str(out_dir)]
    return command


def shot_manifest(spec, spec_path, out_dir, scene_path, frames):
    return {
        "shot_id": spec.get("shot_id") or Path(out_dir).name,
        "spec": str(spec_path),
        "scene": str(scene_path),
        "prompt": compose_prompt(spec),
        "camera_move": spec["camera_move"],
        "camera_detail": spec.get("camera_detail") or "",
        "action": spec.get("action") or "",
        "sound": spec.get("sound") or "",
        "dialogue": spec.get("dialogue") or "",
        "negative_prompt": spec.get("negative_prompt") or "",
        "duration_seconds": spec["duration_seconds"],
        "fps": spec["fps"],
        "resolution": spec["resolution"],
        "frames": frames,
        "references": spec.get("references") or [],
        "created_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    }


def find_previz(directory):
    files = sorted(Path(directory).rglob("*.mp4"), key=lambda p: p.stat().st_mtime, reverse=True)
    if not files:
        raise FileNotFoundError("no MP4 found under " + str(directory))
    return files[0]


def _request():
    import requests  # imported lazily so dry runs and tests need no dependency
    return requests


def upload_to_kie(path, key, remote_name=None):
    refuse_paid_execution("KIE upload")
    requests = _request()
    name = remote_name or Path(path).name
    with open(path, "rb") as handle:
        response = requests.post(
            KIE_FILES,
            headers={"Authorization": "Bearer " + key},
            data={"uploadPath": "videos/user-uploads", "fileName": name},
            files={"file": (name, handle, "video/mp4")},
            timeout=600,
        )
    response.raise_for_status()
    body = response.json()
    if not body.get("success") or body.get("code") != 200:
        raise RuntimeError("KIE upload failed: " + json.dumps(body)[:500])
    return body["data"]["downloadUrl"]


def create_task(payload, key):
    refuse_paid_execution("KIE task creation")
    requests = _request()
    response = requests.post(
        KIE_API + "/jobs/createTask",
        headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"},
        json=payload,
        timeout=120,
    )
    response.raise_for_status()
    body = response.json()
    if body.get("code") != 200:
        raise RuntimeError("KIE createTask failed: " + json.dumps(body)[:500])
    return body["data"]["taskId"]


def poll_task(task_id, key, timeout=900, interval=5):
    refuse_paid_execution("KIE task polling")
    requests = _request()
    deadline = time.time() + timeout
    while time.time() < deadline:
        response = requests.get(
            KIE_API + "/jobs/recordInfo",
            headers={"Authorization": "Bearer " + key},
            params={"taskId": task_id},
            timeout=60,
        )
        response.raise_for_status()
        body = response.json()
        if body.get("code") != 200:
            raise RuntimeError("KIE recordInfo failed: " + json.dumps(body)[:500])
        data = body["data"]
        state = data.get("state")
        if state == "success":
            result = data.get("response") or {}
            if not result.get("resultUrls") and data.get("resultJson"):
                result = json.loads(data["resultJson"])
            urls = result.get("resultUrls") or []
            if not urls:
                raise RuntimeError("KIE task succeeded without resultUrls")
            return urls[0], data
        if state == "fail":
            raise RuntimeError("KIE task failed: " + str(data.get("failMsg") or data.get("failCode")))
        time.sleep(interval)
    raise TimeoutError("KIE task " + task_id + " did not finish in " + str(timeout) + "s")


def download(url, destination):
    refuse_paid_execution("KIE artifact download")
    requests = _request()
    with requests.get(url, stream=True, timeout=600) as response:
        response.raise_for_status()
        with open(destination, "wb") as handle:
            for chunk in response.iter_content(chunk_size=1 << 20):
                handle.write(chunk)
    return destination


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spec", required=True, help="scene spec JSON")
    parser.add_argument("--out", default="runs/latest", help="output directory")
    parser.add_argument("--previz", help="existing playblast MP4; skips cloud Blender")
    parser.add_argument("--test", action="store_true", help="render a first/middle/last JANCTION test and stop before KIE")
    parser.add_argument("--skip-kie", action="store_true", help="stop after the playblast")
    parser.add_argument("--dry-run", action="store_true", help="print commands and payloads only")
    parser.add_argument("--max-yen", type=int, default=300, help="refuse Blender jobs above this estimate")
    parser.add_argument("--timeout", type=int, default=900, help="KIE poll timeout in seconds")
    args = parser.parse_args(argv)
    if args.previz and args.test:
        raise SystemExit("--test renders a fresh Blender test; do not combine it with --previz")
    if not args.dry_run:
        print(
            "standalone paid submission is disabled: this CLI has no ledger, reservation or "
            "unknown-charge reconciliation. Use short_pipeline.py or long_pipeline.py, or "
            "--dry-run for offline inspection.",
            file=sys.stderr)
        return 3

    spec = validate(json.loads(Path(args.spec).read_text(encoding="utf8")))
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    scene_path = out_dir / "scene.py"
    scene_path.write_text(build_scene_script(spec), encoding="utf8")
    print("scene:", scene_path)

    frames = spec["duration_seconds"] * spec["fps"]
    manifest = shot_manifest(spec, args.spec, out_dir, scene_path, frames)
    (out_dir / "shot.json").write_text(json.dumps(manifest, indent=2), encoding="utf8")
    print("shot:", out_dir / "shot.json")

    prep_dir = out_dir / "previz"
    if args.previz:
        previz = Path(args.previz)
        if not previz.exists():
            raise SystemExit("previz not found: " + str(previz))
    else:
        command = render_command(scene_path, spec, prep_dir, args.max_yen, test=args.test)
        print("blender:", " ".join(command))
        if args.dry_run:
            if args.test:
                print("test gate: dry run; no KIE call")
                return 0
            previz = prep_dir / "output.mp4"
        else:
            if not shutil.which("janction-render"):
                raise SystemExit("janction-render not installed: pip install -r requirements.txt")
            if not os.environ.get("JANCTION_RENDER_API_KEY"):
                raise SystemExit("JANCTION_RENDER_API_KEY is not set")
            if args.test:
                result = subprocess.run(command, input=b"", capture_output=True,
                                        text=True, encoding="utf-8", errors="replace")
                output = (result.stdout or "") + (result.stderr or "")
                print(output, end="")
                if result.returncode not in (0, 2):
                    raise SystemExit(f"JANCTION test failed with exit code {result.returncode}")
                match = re.search(r"test job (j_[A-Za-z0-9]+)", output)
                if match:
                    subprocess.run(
                        [janction_bin(), "download", match.group(1), "--out", str(prep_dir)],
                        check=False,
                    )
                print("test gate complete; inspect previz before the full render and KIE call")
                return 0
            subprocess.run(command, check=True)
            previz = find_previz(prep_dir)
    print("previz:", previz)

    if args.skip_kie:
        return 0

    kie_key = os.environ.get("KIE_API_KEY")
    if args.dry_run:
        payload = kie_payload(spec, "https://example.invalid/previz.mp4")
        print("kie upload:", KIE_FILES)
        print("kie task:", json.dumps(payload, indent=2))
        return 0
    if not kie_key:
        raise SystemExit("KIE_API_KEY is not set")

    video_url = upload_to_kie(previz, kie_key)
    print("kie reference:", video_url)
    payload = kie_payload(spec, video_url)
    task_id = create_task(payload, kie_key)
    print("kie task:", task_id)
    result_url, record = poll_task(task_id, kie_key, timeout=args.timeout)
    final = download(result_url, out_dir / "final.mp4")
    print("final:", final)

    run = {
        "spec": args.spec,
        "shot": manifest,
        "previz": str(previz),
        "reference_video_url": video_url,
        "task_id": task_id,
        "credits_consumed": record.get("creditsConsumed"),
        "cost_time_seconds": record.get("costTime"),
        "final": str(final),
        "created_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    }
    (out_dir / "run.json").write_text(json.dumps(run, indent=2), encoding="utf8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
