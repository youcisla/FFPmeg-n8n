import copy
import hashlib
import json
import struct
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parents[1]
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import asset_compiler  # noqa: E402
import cinematic_ir  # noqa: E402
import film_builder  # noqa: E402

KODAK_RUN = HERE / "runs" / "kodak-short-001" / "2026-12-15-assets"


def _glb_json(path):
    raw = Path(path).read_bytes()
    if raw[:4] != b"glTF":
        raise AssertionError("not a GLB: " + str(path))
    length = struct.unpack("<I", raw[12:16])[0]
    return json.loads(raw[20:20 + length].decode("utf8"))


def asset_shot(env="cam_lab_1975", **asset_scene):
    base = {
        "shot_id": "k01", "env": env, "beat": "b01", "start": 0, "end": 48,
        "palette": {"ground": "#10151c", "subject": "#e4e8ec", "accent": "#57d08a"},
        "fov": 50, "camera_path": "keys",
        "camera": [{"f": 0, "pos": [2.9, 1.85, 4.3], "tgt": [0, 1.25, 0]},
                   {"f": 47, "pos": [1.6, 1.5, 2.5], "tgt": [0, 1.2, -0.1]}],
        "asset_scene": {"environment": env, "lighting": "lab_warm"},
    }
    base["asset_scene"].update(asset_scene)
    return base


class AssetLibraryTests(unittest.TestCase):
    def test_library_assets_have_provenance_license_and_files(self):
        library = asset_compiler.load_library()
        self.assertEqual(library["schema"], "ffpmeg.asset-library/v1")
        assets = library["assets"]
        for kind in ("model", "hdri", "character", "animation"):
            self.assertTrue(any(e["kind"] == kind for e in assets.values()), kind)
        for aid, entry in assets.items():
            self.assertIn(entry["license"], {"CC0-1.0", "MIT"}, aid)
            self.assertTrue(entry["source"].startswith("https://"), aid)
            self.assertTrue(entry.get("authors"), aid)
            self.assertTrue(entry.get("files"), aid)
            for f in entry["files"]:
                path = asset_compiler.ASSETS / f["path"]
                self.assertTrue(path.exists(), f["path"])
                self.assertEqual(path.stat().st_size, f["bytes"], f["path"])
                self.assertEqual(len(f["sha256"]), 64, f["path"])

    def test_characters_are_rigged_glb_with_animation_clips(self):
        library = asset_compiler.load_library()
        for cid in ("investigator", "executive", "analyst", "worker"):
            entry = library["assets"][cid]
            self.assertEqual(entry["kind"], "character")
            self.assertEqual(entry["license"], "MIT")
            doc = _glb_json(asset_compiler.ASSETS / entry["file"])
            self.assertTrue(doc.get("skins"), cid)
            self.assertTrue(doc.get("meshes"), cid)
        clips = sorted(k for k, v in library["assets"].items() if v["kind"] == "animation")
        self.assertGreaterEqual(len(clips), 30)
        for required in ("anim_idle_breathe", "anim_walk", "anim_sit_idle", "anim_read_documents",
                         "anim_present_right", "anim_hand_out", "anim_talk_neutral"):
            self.assertIn(required, clips)
        for clip in clips:
            doc = _glb_json(asset_compiler.ASSETS / library["assets"][clip]["file"])
            self.assertEqual(len(doc.get("animations", [])), 1, clip)
            self.assertGreater(len(doc["animations"][0]["channels"]), 100, clip)

    def test_all_prefab_environments_resolve_and_reference_known_assets(self):
        library = asset_compiler.load_library()
        prefabs = asset_compiler.load_prefabs()
        self.assertEqual(set(prefabs["environments"]),
                         {"cam_lab_1975", "eastman_1888", "film_factory", "film_decline",
                          "easy_share", "pocket_cameras", "patents", "chapter_11",
                          "patent_sale", "still_alive"})
        for env_id in prefabs["environments"]:
            shot = asset_shot(env_id)
            resolved, used = asset_compiler.resolve_scene(shot, library, prefabs)
            self.assertTrue(used, env_id)
            self.assertTrue(resolved["props"], env_id)
            for rel in used:
                self.assertTrue((asset_compiler.ASSETS / rel).exists(), rel)


class AssetSceneValidationTests(unittest.TestCase):
    def test_kodak_asset_episode_validates_and_is_deterministic(self):
        episode = json.loads((KODAK_RUN / "episode.json").read_text(encoding="utf8"))
        self.assertEqual(len(episode["shots"]), 10)
        for shot in episode["shots"]:
            cinematic_ir.validate_asset_scene(shot["asset_scene"])
            a = asset_compiler.scene_hash(shot, 1080, 1920, 24, "delivery")
            b = asset_compiler.scene_hash(shot, 1080, 1920, 24, "delivery")
            self.assertEqual(a, b)
            resolved, used = asset_compiler.resolve_scene(shot)
            self.assertTrue(resolved["characters"], shot["shot_id"])
            for char in resolved["characters"]:
                self.assertTrue(char["clips"], shot["shot_id"])
                self.assertIn("url", char)

    def test_hash_changes_when_scene_spec_changes(self):
        shot = asset_shot()
        base = asset_compiler.scene_hash(shot, 540, 960, 24, "draft")
        changed = copy.deepcopy(shot)
        changed["asset_scene"]["characters"] = [
            {"id": "p", "asset": "investigator", "pos": [0, 0, 0],
             "clips": [{"clip": "idle_breathe"}]}]
        self.assertNotEqual(base, asset_compiler.scene_hash(changed, 540, 960, 24, "draft"))
        moved = copy.deepcopy(changed)
        moved["asset_scene"]["characters"][0]["pos"] = [1, 0, 0]
        self.assertNotEqual(asset_compiler.scene_hash(changed, 540, 960, 24, "draft"),
                            asset_compiler.scene_hash(moved, 540, 960, 24, "draft"))

    def test_asset_scene_schema_rejects_bad_input(self):
        bad = asset_shot()
        bad["asset_scene"]["bogus"] = 1
        with self.assertRaises(ValueError):
            cinematic_ir.validate_asset_scene(bad["asset_scene"])
        bad = asset_shot(background="red")
        with self.assertRaises(ValueError):
            cinematic_ir.validate_asset_scene(bad["asset_scene"])
        bad = asset_shot(characters=[
            {"id": "x", "asset": "investigator", "pos": [0, 0, 0]},
            {"id": "x", "asset": "executive", "pos": [1, 0, 0]}])
        with self.assertRaises(ValueError):
            cinematic_ir.validate_asset_scene(bad["asset_scene"])
        with self.assertRaises(ValueError):
            asset_compiler.resolve_scene(asset_shot(
                characters=[{"asset": "investigator", "pos": [0, 0, 0],
                             "clips": [{"clip": "no_such_clip"}]}]))
        with self.assertRaises(ValueError):
            asset_compiler.resolve_scene(asset_shot(
                characters=[{"asset": "no_such_character", "pos": [0, 0, 0]}]))
        with self.assertRaises(ValueError):
            asset_compiler.resolve_scene(asset_shot(environment="no_such_env"))


class AssetCompilerTests(unittest.TestCase):
    def test_html_compiles_asset_runtime_and_original_path_stays_primitive(self):
        shot = asset_shot(characters=[{"id": "inv", "asset": "investigator", "pos": [0.8, 0, 0],
                                        "clips": [{"clip": "idle_breathe", "start": 0}],
                                        "look_at": {"target": [0, 1, 0], "weight": 0.4}}])
        html = asset_compiler.html_for(shot, 540, 960, 24)
        self.assertIn('"three/addons/": "./vendor/"', html)
        self.assertIn("GLTFLoader", html)
        self.assertIn("HDRLoader", html)
        self.assertIn("skeletonClone", html)
        self.assertIn("assetMain", html)
        self.assertIn("__timelines", html)
        self.assertNotIn("__ENVS__", html)
        standard_shot = asset_shot()
        standard_shot.pop("asset_scene")
        standard = film_builder.html_for(standard_shot, 540, 960, 24)
        self.assertIn("ENVS.cam_lab_1975 = function", standard)
        self.assertNotIn("assetMain", standard)

    def test_new_scene_uses_json_only_without_renderer_changes(self):
        runtime_before = asset_compiler.runtime_source()
        shot = asset_shot(env="chapter_11", lighting="office_cool",
                          props=[{"id": "note", "asset": "clipboard", "pos": [0.2, 0.79, -0.4],
                                  "rot": [0, 15, 0], "fit_width": 0.24}],
                          characters=[{"id": "inv", "asset": "analyst", "pos": [0, 0, -1.0],
                                        "clips": [{"clip": "sit_idle", "start": 0, "loop": True}]}])
        resolved, used = asset_compiler.resolve_scene(shot)
        self.assertEqual(resolved["characters"][0]["clips"][0]["url"],
                         "assets/characters/animations/sit_idle.glb")
        self.assertEqual(asset_compiler.runtime_source(), runtime_before)
        html = asset_compiler.html_for(shot, 540, 960, 24, resolved)
        self.assertIn("sit_idle.glb", html)
        self.assertIn("clipboard", html)

    def test_render_cache_hit_skips_hyperframes(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            shot = asset_shot()
            ep = {"fps": 24, "width": 540, "height": 960, "shots": [shot]}
            key = asset_compiler.scene_hash(shot, 540, 960, 24, "draft")
            cache = run / ".shot_cache"
            cache.mkdir()
            payload = b"cached"
            movie = cache / f"k01-{key}.mp4"
            movie.write_bytes(payload)
            (cache / f"k01-{key}.json").write_text(json.dumps({
                "version": asset_compiler.CACHE_VERSION, "key": key,
                "sha256": hashlib.sha256(payload).hexdigest(), "bytes": len(payload),
                "width": 540, "height": 960, "fps": 24, "frames": 48}), encoding="utf8")
            out = asset_compiler.render_shot(run, ep, shot, "draft", "renders")
            self.assertEqual(out.read_bytes(), payload)
            state = json.loads((run / "asset_render_state.json").read_text(encoding="utf8"))
            self.assertTrue(state["k01"]["cache_hit"])
            self.assertEqual(state["k01"]["hash"], key)
            out.write_bytes(b"edited-output")
            self.assertEqual(movie.read_bytes(), payload)

    def test_render_shot_passes_gpu_or_software_flag(self):
        probe = {"width": 540, "height": 960, "fps": 24.0, "frames": 48, "duration": 2.0}

        class FakeProc:
            pid = 0

            def __init__(self):
                self.stdout = iter(["rendered in 1.0s (1 worker)\n"])

            def wait(self):
                return 0

        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            shot = asset_shot()
            ep = {"fps": 24, "width": 540, "height": 960, "shots": [shot]}

            def fake_popen(cmd, **kwargs):
                Path(cmd[cmd.index("-o") + 1]).write_bytes(b"fake-mp4")
                return FakeProc()

            for browser_gpu, flag in ((True, "--browser-gpu"), (False, "--no-browser-gpu")):
                with mock.patch.object(asset_compiler, "_probe_video",
                                       return_value=probe) as probe_mock, \
                        mock.patch.object(asset_compiler.subprocess, "Popen",
                                          side_effect=fake_popen) as popen:
                    asset_compiler.render_shot(run, ep, shot, "draft", "renders", force=True,
                                               workers=1, browser_gpu=browser_gpu)
                cmd = popen.call_args.args[0]
                self.assertIn(flag, cmd)
                self.assertNotIn("--no-browser-gpu" if browser_gpu else "--browser-gpu", cmd)
                probe_mock.assert_called_once_with(Path(cmd[cmd.index("-o") + 1]))
            for meta_path in (run / ".shot_cache").glob("k01-*.json"):
                meta = json.loads(meta_path.read_text(encoding="utf8"))
                self.assertEqual(set(meta), {"version", "key", "sha256", "bytes",
                                             "width", "height", "fps", "frames"})
                self.assertEqual(meta["sha256"], hashlib.sha256(b"fake-mp4").hexdigest())
                self.assertEqual(meta["bytes"], len(b"fake-mp4"))


class CacheIntegrityTests(unittest.TestCase):
    PROBE = {"width": 540, "height": 960, "fps": 24.0, "frames": 48, "duration": 2.0}

    def _setup(self, tmp):
        run = Path(tmp)
        shot = asset_shot()
        ep = {"fps": 24, "width": 540, "height": 960, "shots": [shot]}
        return run, shot, ep

    def _fake_render(self, payload, calls):
        class FakeProc:
            pid = 0

            def __init__(self):
                self.stdout = iter(["rendered in 1.0s (3 workers)\n"])

            def wait(self):
                return 0

        def fake_popen(cmd, **kwargs):
            calls.append(cmd)
            target = Path(cmd[cmd.index("-o") + 1])
            value = payload(len(calls)) if callable(payload) else payload
            target.write_bytes(value)
            return FakeProc()

        return fake_popen

    def test_hash_changes_for_render_settings_vendor_kit_and_version(self):
        shot = asset_shot()
        base = asset_compiler.scene_hash(shot, 540, 960, 24, "draft")
        self.assertNotEqual(
            base, asset_compiler.scene_hash(shot, 540, 960, 24, "draft", browser_gpu=False))
        self.assertNotEqual(
            base, asset_compiler.scene_hash(shot, 540, 960, 24, "draft", workers=1))
        with mock.patch.object(asset_compiler, "CACHE_VERSION", "ffpmeg.shot-cache/test"):
            self.assertNotEqual(base, asset_compiler.scene_hash(shot, 540, 960, 24, "draft"))
        with mock.patch.object(asset_compiler, "HYPERFRAMES", "hyperframes@9.9.9"):
            self.assertNotEqual(base, asset_compiler.scene_hash(shot, 540, 960, 24, "draft"))
        with mock.patch.object(asset_compiler.shortfilm, "KIT_JS",
                               asset_compiler.shortfilm.KIT_JS + "\n// altered"):
            self.assertNotEqual(base, asset_compiler.scene_hash(shot, 540, 960, 24, "draft"))
        with tempfile.TemporaryDirectory() as tmp:
            vendor = Path(tmp)
            for rel in asset_compiler.VENDOR_FILES:
                source = asset_compiler.shortfilm.VENDOR / rel
                target = vendor / rel
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(source.read_bytes())
            with mock.patch.object(asset_compiler.shortfilm, "VENDOR", vendor):
                reference = asset_compiler.scene_hash(shot, 540, 960, 24, "draft")
                self.assertEqual(base, reference)
                target = vendor / "gsap.min.js"
                target.write_bytes(target.read_bytes() + b"\n// altered")
                altered = asset_compiler.scene_hash(shot, 540, 960, 24, "draft")
                self.assertNotEqual(reference, altered)
                target.unlink()
                with self.assertRaises(FileNotFoundError):
                    asset_compiler.scene_hash(shot, 540, 960, 24, "draft")

    def test_stale_registry_rejected_before_hashing(self):
        shot = asset_shot()
        prefabs = asset_compiler.load_prefabs()
        library = asset_compiler.load_library()
        _, used = asset_compiler.resolve_scene(shot, library, prefabs)
        registry_paths = {entry["path"] for asset in library["assets"].values()
                          for entry in asset.get("files", [])}
        target = sorted(rel for rel in used if rel in registry_paths)[0]
        stale_digest = copy.deepcopy(library)
        for asset in stale_digest["assets"].values():
            for entry in asset.get("files", []):
                if entry["path"] == target:
                    entry["sha256"] = "0" * 64
        with self.assertRaises(ValueError):
            asset_compiler.scene_hash(shot, 540, 960, 24, "draft", stale_digest, prefabs)
        stale_size = copy.deepcopy(library)
        for asset in stale_size["assets"].values():
            for entry in asset.get("files", []):
                if entry["path"] == target:
                    entry["bytes"] = entry["bytes"] + 1
        with self.assertRaises(ValueError):
            asset_compiler.scene_hash(shot, 540, 960, 24, "draft", stale_size, prefabs)

    def test_nonempty_junk_interrupted_pair_and_corrupt_digest_are_misses(self):
        with tempfile.TemporaryDirectory() as tmp:
            run, shot, ep = self._setup(tmp)
            key = asset_compiler.scene_hash(shot, 540, 960, 24, "draft")
            cache_dir = run / ".shot_cache"
            cache_dir.mkdir()
            movie_path = cache_dir / f"k01-{key}.mp4"
            meta_path = cache_dir / f"k01-{key}.json"
            movie_path.write_bytes(b"nonempty-junk")
            calls = []
            with mock.patch.object(asset_compiler, "_probe_video", return_value=self.PROBE), \
                    mock.patch.object(asset_compiler.subprocess, "Popen",
                                      side_effect=self._fake_render(b"fresh-movie", calls)):
                out = asset_compiler.render_shot(run, ep, shot, "draft", "renders")
            self.assertEqual(len(calls), 1)
            self.assertEqual(out.read_bytes(), b"fresh-movie")
            meta = json.loads(meta_path.read_text(encoding="utf8"))
            self.assertEqual(set(meta), {"version", "key", "sha256", "bytes",
                                         "width", "height", "fps", "frames"})
            self.assertEqual(meta["sha256"], hashlib.sha256(b"fresh-movie").hexdigest())
            movie_path.unlink()
            calls.clear()
            with mock.patch.object(asset_compiler, "_probe_video", return_value=self.PROBE), \
                    mock.patch.object(asset_compiler.subprocess, "Popen",
                                      side_effect=self._fake_render(b"second-movie", calls)):
                out = asset_compiler.render_shot(run, ep, shot, "draft", "renders")
            self.assertEqual(len(calls), 1)
            self.assertEqual(out.read_bytes(), b"second-movie")
            calls.clear()
            for _ in range(2):
                with mock.patch.object(asset_compiler.subprocess, "Popen",
                                       side_effect=AssertionError("renderer called")):
                    out = asset_compiler.render_shot(run, ep, shot, "draft", "renders")
                self.assertEqual(out.read_bytes(), b"second-movie")
            state = json.loads((run / "asset_render_state.json").read_text(encoding="utf8"))
            self.assertTrue(state["k01"]["cache_hit"])
            movie_path.write_bytes(b"corrupt-movie")
            calls.clear()
            with mock.patch.object(asset_compiler, "_probe_video", return_value=self.PROBE), \
                    mock.patch.object(asset_compiler.subprocess, "Popen",
                                      side_effect=self._fake_render(b"third-movie", calls)):
                out = asset_compiler.render_shot(run, ep, shot, "draft", "renders")
            self.assertEqual(len(calls), 1)
            self.assertEqual(out.read_bytes(), b"third-movie")
            meta = json.loads(meta_path.read_text(encoding="utf8"))
            self.assertEqual(meta["sha256"], hashlib.sha256(b"third-movie").hexdigest())

    def test_wrong_mode_or_workers_does_not_reuse_cache(self):
        with tempfile.TemporaryDirectory() as tmp:
            run, shot, ep = self._setup(tmp)
            calls = []
            with mock.patch.object(asset_compiler, "_probe_video", return_value=self.PROBE), \
                    mock.patch.object(asset_compiler.subprocess, "Popen",
                                      side_effect=self._fake_render(
                                          lambda n: f"movie-{n}".encode(), calls)):
                asset_compiler.render_shot(run, ep, shot, "draft", "renders",
                                           workers=3, browser_gpu=True)
                asset_compiler.render_shot(run, ep, shot, "draft", "renders",
                                           workers=3, browser_gpu=False)
                asset_compiler.render_shot(run, ep, shot, "draft", "renders",
                                           workers=1, browser_gpu=True)
                hit = asset_compiler.render_shot(run, ep, shot, "draft", "renders",
                                                 workers=3, browser_gpu=True)
            self.assertEqual(len(calls), 3)
            self.assertEqual(hit.read_bytes(), b"movie-1")
            self.assertEqual(len(list((run / ".shot_cache").glob("k01-*.mp4"))), 3)

    def test_failed_video_validation_keeps_previous_output_and_cache(self):
        with tempfile.TemporaryDirectory() as tmp:
            run, shot, ep = self._setup(tmp)
            key = asset_compiler.scene_hash(shot, 540, 960, 24, "draft")
            cache_dir = run / ".shot_cache"
            calls = []
            with mock.patch.object(asset_compiler, "_probe_video", return_value=self.PROBE), \
                    mock.patch.object(asset_compiler.subprocess, "Popen",
                                      side_effect=self._fake_render(b"good-movie", calls)):
                out = asset_compiler.render_shot(run, ep, shot, "draft", "renders")
            meta_before = (cache_dir / f"k01-{key}.json").read_bytes()
            cache_before = (cache_dir / f"k01-{key}.mp4").read_bytes()
            calls.clear()
            bad_probe = dict(self.PROBE, frames=47)
            with mock.patch.object(asset_compiler, "_probe_video", return_value=bad_probe), \
                    mock.patch.object(asset_compiler.subprocess, "Popen",
                                      side_effect=self._fake_render(b"bad-movie", calls)):
                with self.assertRaises(ValueError):
                    asset_compiler.render_shot(run, ep, shot, "draft", "renders", force=True)
            self.assertEqual(len(calls), 1)
            self.assertEqual(out.read_bytes(), b"good-movie")
            self.assertEqual((cache_dir / f"k01-{key}.mp4").read_bytes(), cache_before)
            self.assertEqual((cache_dir / f"k01-{key}.json").read_bytes(), meta_before)
            leftovers = [p.name for p in list(cache_dir.iterdir()) + list((run / "renders").iterdir())
                         if ".tmp" in p.name]
            self.assertEqual(leftovers, [])

    def test_warm_median_under_five_percent_of_cold_wall(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            shot = asset_shot(env="easy_share")
            ep = {"fps": 24, "width": 540, "height": 960, "shots": [shot]}
            calls = []

            class FakeProc:
                pid = 0

                def __init__(self):
                    self.stdout = iter(["rendered in 20.0s (3 workers)\n"])

                def wait(self):
                    return 0

            def slow_render(cmd, **kwargs):
                calls.append(cmd)
                time.sleep(20.0)
                Path(cmd[cmd.index("-o") + 1]).write_bytes(b"warm-movie")
                return FakeProc()

            with mock.patch.object(asset_compiler, "_probe_video", return_value=self.PROBE), \
                    mock.patch.object(asset_compiler.subprocess, "Popen", side_effect=slow_render):
                start = time.perf_counter()
                asset_compiler.render_shot(run, ep, shot, "draft", "renders")
                cold = time.perf_counter() - start
            self.assertEqual(len(calls), 1)
            warm = []
            with mock.patch.object(asset_compiler.subprocess, "Popen",
                                   side_effect=AssertionError("renderer called")):
                for _ in range(3):
                    start = time.perf_counter()
                    asset_compiler.render_shot(run, ep, shot, "draft", "renders")
                    warm.append(time.perf_counter() - start)
            warm.sort()
            self.assertLess(warm[len(warm) // 2], cold * 0.05)

    def test_truncated_output_is_rejected_before_publishing_cache(self):
        with tempfile.TemporaryDirectory() as tmp:
            run, shot, ep = self._setup(tmp)
            key = asset_compiler.scene_hash(shot, 540, 960, 24, "draft")
            calls = []
            with mock.patch.object(
                    asset_compiler, "_probe_video",
                    side_effect=ValueError("ffprobe failed: moov atom not found")), \
                    mock.patch.object(asset_compiler.subprocess, "Popen",
                                      side_effect=self._fake_render(b"trunc", calls)):
                with self.assertRaises(ValueError):
                    asset_compiler.render_shot(run, ep, shot, "draft", "renders")
            self.assertEqual(len(calls), 1)
            self.assertFalse((run / "renders" / "k01.mp4").exists())
            cache_dir = run / ".shot_cache"
            self.assertFalse((cache_dir / f"k01-{key}.mp4").exists())
            self.assertFalse((cache_dir / f"k01-{key}.json").exists())
            self.assertEqual([p.name for p in list(cache_dir.iterdir()) + list((run / "renders").iterdir())
                              if ".tmp" in p.name], [])

    def test_truncated_cache_entry_is_a_miss_and_gets_rerendered(self):
        with tempfile.TemporaryDirectory() as tmp:
            run, shot, ep = self._setup(tmp)
            key = asset_compiler.scene_hash(shot, 540, 960, 24, "draft")
            cache_dir = run / ".shot_cache"
            cache_dir.mkdir()
            payload = b"valid-cache-movie"
            movie_path = cache_dir / f"k01-{key}.mp4"
            movie_path.write_bytes(payload[:-5])
            (cache_dir / f"k01-{key}.json").write_text(json.dumps({
                "version": asset_compiler.CACHE_VERSION, "key": key,
                "sha256": hashlib.sha256(payload).hexdigest(), "bytes": len(payload),
                "width": 540, "height": 960, "fps": 24, "frames": 48}), encoding="utf8")
            calls = []
            with mock.patch.object(asset_compiler, "_probe_video", return_value=self.PROBE), \
                    mock.patch.object(asset_compiler.subprocess, "Popen",
                                      side_effect=self._fake_render(b"fresh-movie", calls)):
                out = asset_compiler.render_shot(run, ep, shot, "draft", "renders")
            self.assertEqual(len(calls), 1)
            self.assertEqual(out.read_bytes(), b"fresh-movie")
            meta = json.loads((cache_dir / f"k01-{key}.json").read_text(encoding="utf8"))
            self.assertEqual(meta["bytes"], len(b"fresh-movie"))
            self.assertEqual(meta["sha256"], hashlib.sha256(b"fresh-movie").hexdigest())

    def test_path_escape_and_reparse_points_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            run, shot, ep = self._setup(tmp)
            for bad_subdir in ("../escape", "/absolute", "a/../../b"):
                with self.assertRaises(ValueError):
                    asset_compiler.render_shot(run, ep, shot, "draft", bad_subdir)
            bad_shot = copy.deepcopy(shot)
            bad_shot["shot_id"] = "../escape"
            with self.assertRaises(ValueError):
                asset_compiler.render_shot(run, ep, bad_shot, "draft", "renders")
            with mock.patch.object(asset_compiler, "_is_reparse_point",
                                   side_effect=lambda p: Path(p).name == ".shot_cache"):
                with self.assertRaises(ValueError):
                    asset_compiler.render_shot(run, ep, shot, "draft", "renders")


class TextureMaterialTests(unittest.TestCase):
    def _prefabs(self):
        return {
            "materials": {"brick": {
                "color": "#8a7a66", "roughness": 0.9,
                "textures": {"map": "textures/wall.jpg", "normal_map": "textures/wall.jpg"},
                "repeat": [2, 3], "normal_scale": 0.8}},
            "lighting": {},
            "environments": {"env": {"shell": [{"size": [2, 2, 0.2], "material": "brick"}]}},
        }

    def test_texture_material_resolves_used_files_and_validates_paths(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "textures").mkdir()
            texture = root / "textures" / "wall.jpg"
            texture.write_bytes(b"fake-jpg")
            shot = asset_shot(env="env")
            shot["asset_scene"].pop("lighting", None)
            prefabs = self._prefabs()
            library = {"assets": {}}
            with mock.patch.object(asset_compiler, "ASSETS", root):
                resolved, used = asset_compiler.resolve_scene(shot, library, prefabs)
                mat = resolved["shell"][0]["material"]
                self.assertEqual(mat["textures"]["map"], "assets/textures/wall.jpg")
                self.assertEqual(mat["color"], "#8a7a66")
                self.assertEqual(mat["repeat"], [2, 3])
                self.assertEqual(mat["normal_scale"], 0.8)
                self.assertIn("textures/wall.jpg", used)
                h1 = asset_compiler.scene_hash(shot, 540, 960, 24, "draft", library, prefabs)
                texture.write_bytes(b"other-jpg")
                h2 = asset_compiler.scene_hash(shot, 540, 960, 24, "draft", library, prefabs)
                self.assertNotEqual(h1, h2)
                bad = copy.deepcopy(prefabs)
                bad["materials"]["brick"]["textures"]["map"] = "textures/missing.jpg"
                with self.assertRaises(ValueError):
                    asset_compiler.resolve_scene(shot, library, bad)
                escape = copy.deepcopy(prefabs)
                escape["materials"]["brick"]["textures"]["map"] = "../README.md"
                with self.assertRaises(ValueError):
                    asset_compiler.resolve_scene(shot, library, escape)
                plain = copy.deepcopy(prefabs)
                plain["materials"]["brick"].pop("textures")
                resolved2, used2 = asset_compiler.resolve_scene(shot, library, plain)
                self.assertEqual(resolved2["shell"][0]["material"]["color"], "#8a7a66")
                self.assertNotIn("textures/wall.jpg", used2)


if __name__ == "__main__":
    unittest.main()
