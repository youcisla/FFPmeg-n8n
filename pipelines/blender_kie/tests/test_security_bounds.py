"""Regression pins for the pipeline trust boundaries (IMP-B4).

Covers the KIE reference-URL allowlist (SSRF), run-directory confinement,
subprocess argument shape, and dry-run immutability. Every test is offline:
subprocess and HTTP entry points are replaced with recorders.
"""

import io
import json
import os
import struct
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import build_scene  # noqa: E402
import forma_preview  # noqa: E402
import long_pipeline as lp  # noqa: E402
import threejs_previz  # noqa: E402

SERIES_PATH = ROOT / "tests" / "fixtures" / "series_8min.json"
SERIES = json.loads(SERIES_PATH.read_text(encoding="utf8"))

SPEC = {
    "prompt": "a capsule meets a cube",
    "duration_seconds": 8,
    "fps": 24,
    "resolution": [480, 854],
    "camera_move": "orbit",
    "palette": {"ground": "#d9c7a3", "subject": "#e05a3f", "accent": "#1f2a44"},
}
PNG_IHDR = (b"\x89PNG\r\n\x1a\n" + struct.pack(">I", 13) + b"IHDR"
            + struct.pack(">II", 512, 512))


class ReferenceUrlAllowlistTests(unittest.TestCase):
    """KIE fetches these URLs server-side, so the validator is an SSRF gate."""

    def test_only_the_documented_cdn_hosts_over_https_are_accepted(self):
        for host in sorted(build_scene.REFERENCE_HOSTS):
            for url in (f"https://{host}/asset.mp4", f"https://{host}:443/asset.mp4"):
                build_scene._validate_reference_url(url)

    def test_other_scheme_host_port_and_credentials_are_rejected(self):
        rejected = [
            "http://tempfile.redpandaai.co/asset.mp4",
            "https://redpandaai.co/asset.mp4",
            "https://tempfile.redpandaai.co.evil.example/asset.mp4",
            "https://user@tempfile.redpandaai.co/asset.mp4",
            "https://user:pass@tempfile.redpandaai.co/asset.mp4",
            "https://tempfile.redpandaai.co:8443/asset.mp4",
            "https://tempfile.redpandaai.co:80/asset.mp4",
        ]
        for url in rejected:
            with self.assertRaises(ValueError, msg=url):
                build_scene._validate_reference_url(url)

    def test_path_traversal_urls_are_rejected(self):
        for url in (
            "https://tempfile.redpandaai.co/../../etc/passwd",
            "https://tempfile.redpandaai.co/%2e%2e/%2e%2e/etc/passwd",
            "https://tempfile.redpandaai.co/./asset.mp4",
            # Nested encodings and backslashes survive a single unquote.
            "https://tempfile.redpandaai.co/%252e%252e/%252e%252e/etc/passwd",
            "https://tempfile.redpandaai.co/%252E%252e/%252E%252e/etc/passwd",
            "https://tempfile.redpandaai.co/..%5C..%5Cetc/passwd",
            "https://tempfile.redpandaai.co/..%2f..%2fetc/passwd",
            "https://tempfile.redpandaai.co/%2E%2E/%2E%2E/etc/passwd",
            "https://tempfile.redpandaai.co/%2525252e%2525252e/etc/passwd",
            "https://tempfile.redpandaai.co/%2525/asset.mp4",
        ):
            with self.assertRaises(ValueError, msg=url):
                build_scene._validate_reference_url(url)

    def test_normal_encoded_paths_still_pass(self):
        for url in (
            "https://tempfile.redpandaai.co/a%20b.mp4",
            "https://tempfile.redpandaai.co/asset.v2.mp4",
            "https://tempfile.redpandaai.co/0f8fad5b-d9cb-469f-a165-70867728950e.mp4",
        ):
            build_scene._validate_reference_url(url)

    def test_reference_validation_reaches_the_spec_path(self):
        spec = json.loads(json.dumps(SPEC))
        spec["references"] = [{
            "name": "sheet", "role": "prop",
            "url": "https://tempfile.redpandaai.co/../../etc/passwd",
        }]
        with self.assertRaises(ValueError):
            build_scene.validate(spec)

    def test_reachability_probe_sends_no_request_to_a_rejected_host(self):
        calls = []

        def network(*args, **kwargs):
            calls.append(args)
            raise AssertionError("network")

        with mock.patch.object(lp.pipeline, "_request", side_effect=network):
            self.assertFalse(lp._url_reachable("https://evil.example/x.mp4"))
        self.assertEqual(calls, [])


class RunPathConfinementTests(unittest.TestCase):
    """Run artifacts are only read from ./runs/<series_id>/<run_id>."""

    def setUp(self):
        self._cwd = Path.cwd()

    def tearDown(self):
        os.chdir(self._cwd)

    def test_relative_run_dir_is_accepted_but_escapes_are_not(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            (tmp / "runs" / SERIES["series_id"] / SERIES["run_id"]).mkdir(parents=True)
            try:
                os.chdir(tmp)
                good = lp.validate_run_path(
                    f"runs/{SERIES['series_id']}/{SERIES['run_id']}", SERIES)
                self.assertEqual(good.name, SERIES["run_id"])
                for bad in (
                    f"runs/{SERIES['series_id']}/{SERIES['run_id']}/../escape",
                    f"runs/{SERIES['series_id']}/other",
                    str(tmp / "outside"),
                    "/etc/passwd",
                ):
                    with self.assertRaises(ValueError, msg=bad):
                        lp.validate_run_path(bad, SERIES)
            finally:
                os.chdir(self._cwd)

    def test_symlinked_run_dir_resolving_outside_the_root_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            parent = tmp / "runs" / SERIES["series_id"]
            parent.mkdir(parents=True)
            outside = tmp / "outside"
            outside.mkdir()
            try:
                os.symlink(outside, parent / SERIES["run_id"], target_is_directory=True)
            except OSError as error:
                self.skipTest("symlinks unavailable: " + str(error))
            try:
                os.chdir(tmp)
                with self.assertRaises(ValueError):
                    lp.validate_run_path(
                        f"runs/{SERIES['series_id']}/{SERIES['run_id']}", SERIES)
            finally:
                os.chdir(self._cwd)

    def test_a_resolved_escape_is_rejected_even_without_symlink_rights(self):
        # Simulates the value resolve() returns for a link pointing out of runs/.
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            try:
                os.chdir(tmp)
                raw = Path("runs") / SERIES["series_id"] / SERIES["run_id"]
                outside = (tmp / "outside").resolve()
                real_resolve = Path.resolve

                def fake_resolve(self, *args, **kwargs):
                    if self == raw:
                        return outside
                    return real_resolve(self, *args, **kwargs)

                with mock.patch.object(Path, "resolve", fake_resolve):
                    with self.assertRaises(ValueError):
                        lp.validate_run_path(str(raw), SERIES)
            finally:
                os.chdir(self._cwd)


class SubprocessShapeTests(unittest.TestCase):
    """Offline paths build argv lists; nothing is handed to a shell."""

    def test_shell_entry_points_do_not_exist_in_the_boundary_modules(self):
        for name in ("build_scene.py", "probe.py", "forma_preview.py",
                     "threejs_previz.py"):
            source = (ROOT / name).read_text(encoding="utf8")
            self.assertNotIn("shell=True", source, name)
            self.assertNotIn("os.system(", source, name)

    def test_forma_preview_passes_an_argv_list_without_a_shell(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            spec_path = tmp / "spec.json"
            spec_path.write_text(json.dumps(SPEC), encoding="utf8")
            forma = tmp / "forma.exe"
            calls = []

            def fake_run(command, **kwargs):
                calls.append((command, kwargs))
                args = list(command)
                Path(args[args.index("--out") + 1]).write_bytes(b"glTF")
                Path(args[args.index("--render") + 1]).write_bytes(PNG_IHDR)
                return SimpleNamespace(returncode=0, stdout="", stderr="")

            with mock.patch.object(forma_preview.subprocess, "run",
                                   side_effect=fake_run):
                manifest = forma_preview.render_preview(
                    spec_path, tmp / "out", forma=str(forma))
        self.assertEqual((manifest["width"], manifest["height"]), (512, 512))
        command, kwargs = calls[0]
        self.assertIsInstance(command, list)
        self.assertEqual(command[0], str(forma))
        self.assertFalse(kwargs.get("shell", False))

    def test_forma_bin_from_the_environment_is_used_directly(self):
        with mock.patch.dict(forma_preview.os.environ,
                             {"FORMA_BIN": "C:/tools/forma"}, clear=False):
            self.assertEqual(forma_preview._forma_command(None), ["C:/tools/forma"])

    def test_threejs_project_generation_starts_no_process(self):
        scene = {"fps": 24, "frames": 360,
                 "environment": {"palette": {"ground": "#101010"}},
                 "objects": [], "camera": {"keyframes": []}, "actions": []}
        with tempfile.TemporaryDirectory() as tmp, \
                mock.patch("subprocess.run") as run, \
                mock.patch("subprocess.Popen") as popen:
            index = threejs_previz.write_project(scene, tmp)
            self.assertTrue(index.exists())
        run.assert_not_called()
        popen.assert_not_called()

    def test_plain_dry_run_plan_starts_no_process_and_touches_no_network(self):
        args = SimpleNamespace(series=str(SERIES_PATH), out=None,
                               dry_run=True, forma_preview=False)
        with mock.patch.object(lp.subprocess, "run",
                               side_effect=AssertionError("subprocess")) as run, \
                mock.patch.object(lp.subprocess, "Popen",
                                  side_effect=AssertionError("subprocess")) as popen, \
                mock.patch.object(lp.pipeline, "_request",
                                  side_effect=AssertionError("network")), \
                mock.patch.object(lp.forma_preview, "render_preview",
                                  side_effect=AssertionError("forma")), \
                redirect_stdout(io.StringIO()) as printed:
            self.assertEqual(lp.command_plan(args), 0)
        run.assert_not_called()
        popen.assert_not_called()
        self.assertTrue(json.loads(printed.getvalue())["dry_run"])


class DryRunStateTests(unittest.TestCase):
    """A dry run must leave the ledger and approval manifest byte-identical."""

    def setUp(self):
        self._cwd = Path.cwd()

    def tearDown(self):
        os.chdir(self._cwd)

    def test_plan_dry_run_does_not_mutate_ledger_or_approval(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            run = tmp / "runs" / SERIES["series_id"] / SERIES["run_id"]
            run.mkdir(parents=True)
            (run / "ledger.json").write_text('{"entries": []}', encoding="utf8")
            (run / "approval_v2.json").write_text(
                '{"schema_version": 2}', encoding="utf8")
            before = {path.name: path.read_bytes() for path in run.iterdir()}
            try:
                os.chdir(tmp)
                args = SimpleNamespace(
                    series=str(SERIES_PATH),
                    out=f"runs/{SERIES['series_id']}/{SERIES['run_id']}",
                    dry_run=True, forma_preview=False)
                with mock.patch.object(lp.subprocess, "run",
                                       side_effect=AssertionError("subprocess")), \
                        redirect_stdout(io.StringIO()):
                    self.assertEqual(lp.command_plan(args), 0)
                after = {path.name: path.read_bytes() for path in run.iterdir()}
            finally:
                os.chdir(self._cwd)
        self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
