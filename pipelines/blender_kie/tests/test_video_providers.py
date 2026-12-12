"""Provider adapters, compiler and selector (P3-1..P3-4)."""

import json
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import prompt_compiler  # noqa: E402
import provider_caps  # noqa: E402
import video_providers  # noqa: E402

MINI = "bytedance/seedance-2-mini"
SHOT = json.loads((ROOT / "cinematic.example.json").read_text(encoding="utf8"))["shots"][0]


class CompilerTests(unittest.TestCase):
    def test_kie_prompt_contains_fields_and_tags(self):
        prompt = prompt_compiler.compile_shot(SHOT, "kie", image_count=2)
        self.assertIn("video store shelves", prompt)
        self.assertIn("Camera: slow pan across the shelf wall", prompt)
        self.assertIn("Avoid: text, logos, real people", prompt)
        self.assertIn("@image1 @image2", prompt)
        self.assertIn("Stylized 3D clay render", prompt)

    def test_mock_and_unknown_provider(self):
        self.assertTrue(prompt_compiler.compile_shot(SHOT, "mock").endswith("[mock]"))
        with self.assertRaises(ValueError):
            prompt_compiler.compile_shot(SHOT, "nope")


class KieAdapterTests(unittest.TestCase):
    def setUp(self):
        provider_caps.SPEND_QUALIFICATIONS.clear()

    def adapter(self):
        return video_providers.KieAdapter()

    def payload(self):
        return self.adapter().payload(
            "prompt", MINI, 15, "https://tempfile.redpandaai.co/x.mp4",
            images=["https://tempfile.redpandaai.co/a.png"])

    def test_payload_shape(self):
        payload = self.payload()
        self.assertEqual(payload["model"], MINI)
        self.assertEqual(payload["input"]["duration"], 15)
        self.assertEqual(payload["input"]["resolution"], "480p")
        self.assertEqual(payload["input"]["reference_video_urls"],
                         ["https://tempfile.redpandaai.co/x.mp4"])
        self.assertEqual(payload["input"]["reference_image_urls"],
                         ["https://tempfile.redpandaai.co/a.png"])
        self.assertFalse(payload["input"]["generate_audio"])

    def test_spend_check_requires_qualification(self):
        with self.assertRaises(provider_caps.CapabilityError):
            self.adapter().check(MINI, 15, 15, 1)
        with mock.patch.dict(provider_caps.SPEND_QUALIFICATIONS, {(MINI, 15.0): "t"}):
            self.adapter().check(MINI, 15, 15, 1)

    def test_submit_and_poll_delegate(self):
        with mock.patch.object(video_providers.pipeline, "create_task",
                               return_value="task-1") as create, \
                mock.patch.object(video_providers.pipeline, "poll_task",
                                  return_value=("url", {"creditsConsumed": 72})) as poll:
            adapter = self.adapter()
            self.assertEqual(adapter.submit({"x": 1}, "k"), "task-1")
            self.assertEqual(adapter.poll("task-1", "k"), ("url", {"creditsConsumed": 72}))
        create.assert_called_once_with({"x": 1}, "k")
        poll.assert_called_once_with("task-1", "k", timeout=900)


class MockProviderTests(unittest.TestCase):
    def test_success_flow(self):
        provider = video_providers.MockProvider()
        task = provider.submit({"x": 1}, "k")
        url, record = provider.poll(task, "k")
        self.assertEqual(url, "https://tempfile.redpandaai.co/mock.mp4")
        self.assertEqual(record["creditsConsumed"], 72)
        self.assertEqual(len(provider.submitted), 1)

    def test_terminal_failure(self):
        provider = video_providers.MockProvider(outcomes=["fail"])
        task = provider.submit({"x": 1}, "k")
        with self.assertRaisesRegex(video_providers.ProviderError, "mock task failed"):
            provider.poll(task, "k")


class SelectorTests(unittest.TestCase):
    def test_cheapest_eligible_and_disabled_excluded(self):
        choice = video_providers.select([MINI, "bytedance/seedance-2-5", "unknown"], 15, 15)
        self.assertEqual(choice["model"], MINI)
        self.assertEqual(choice["credits"], 72)

    def test_require_paid_excludes_provisional(self):
        with self.assertRaises(provider_caps.CapabilityError):
            video_providers.select([MINI], 15, 15, require_paid=True)

    def test_no_eligible_model(self):
        with self.assertRaises(provider_caps.CapabilityError):
            video_providers.select(["unknown"], 15, 15)


if __name__ == "__main__":
    unittest.main()
