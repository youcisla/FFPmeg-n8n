import copy
import json
import struct
import sys
import tempfile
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
            (cache / f"k01-{key}.mp4").write_bytes(b"cached")
            out = asset_compiler.render_shot(run, ep, shot, "draft", "renders")
            self.assertEqual(out.read_bytes(), b"cached")
            state = json.loads((run / "asset_render_state.json").read_text(encoding="utf8"))
            self.assertTrue(state["k01"]["cache_hit"])
            self.assertEqual(state["k01"]["hash"], key)

    def test_render_shot_passes_gpu_or_software_flag(self):
        from unittest import mock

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
                with mock.patch.object(asset_compiler.subprocess, "Popen", side_effect=fake_popen) as popen:
                    asset_compiler.render_shot(run, ep, shot, "draft", "renders", force=True,
                                               workers=1, browser_gpu=browser_gpu)
                cmd = popen.call_args.args[0]
                self.assertIn(flag, cmd)
                self.assertNotIn("--no-browser-gpu" if browser_gpu else "--browser-gpu", cmd)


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
