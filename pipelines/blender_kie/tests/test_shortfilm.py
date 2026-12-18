import json
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parents[1]
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import shortfilm
import shortfilm_post
import timeline


class ShotSpecTests(unittest.TestCase):
    def test_shots_are_contiguous_and_cover_the_film(self):
        expected_start = 0
        for shot in shortfilm.SHOTS:
            self.assertEqual(shot["start"], expected_start, shot["shot_id"])
            self.assertLess(shot["start"], shot["end"], shot["shot_id"])
            expected_start = shot["end"]
        self.assertEqual(expected_start, shortfilm.TOTAL_FRAMES)

    def test_every_shot_targets_a_known_environment(self):
        html = shortfilm.html_for(shortfilm.SHOTS[0], 540, 960)
        for shot in shortfilm.SHOTS:
            self.assertIn(f"ENVS.{shot['env']} = function", html, shot["env"])

    def test_rendered_html_has_no_unresolved_placeholders(self):
        for shot in shortfilm.SHOTS:
            html = shortfilm.html_for(shot, 1080, 1920)
            self.assertEqual(re.findall(r"__[A-Z]{3,}__", html), [], shot["shot_id"])
            self.assertIn('data-composition-id="main"', html)
            self.assertIn("__timelines", html)
            self.assertIn(f'"frames": {shot["end"] - shot["start"]}', html)

    def test_camera_keys_span_the_shot(self):
        for shot in shortfilm.SHOTS:
            if shot["camera_path"] == "orbit":
                self.assertIn("orbit", shot, shot["shot_id"])
                continue
            keys = shot["camera"]
            self.assertEqual(keys[0]["f"], shot["start"], shot["shot_id"])
            self.assertEqual(keys[-1]["f"], shot["end"], shot["shot_id"])

    def test_draft_and_delivery_widths_both_emit(self):
        for width, height in ((540, 960), (1080, 1920)):
            html = shortfilm.html_for(shortfilm.SHOTS[1], width, height)
            self.assertIn(f"width: {width}px", html)
            self.assertIn(f'data-height="{height}"', html)


class CaptionRefitTests(unittest.TestCase):
    def test_long_beat_is_split_into_two_line_cues(self):
        text = ("Dish Network bought what remained for about three hundred twenty "
                "million dollars in the spring of that year")
        cues = [{"start_frame": 0, "end_frame": 120, "lines": [text]}]
        out = shortfilm_post.refit_for_burn(cues, limit=30)
        self.assertGreater(len(out), 1)
        for cue in out:
            self.assertLessEqual(len(cue["lines"]), 2)
            for line in cue["lines"]:
                self.assertLessEqual(len(line), 30)

    def test_refit_is_monotonic_and_preserves_words(self):
        text = "In 2000, Netflix reportedly offered to sell itself to Blockbuster for fifty million dollars."
        cues = [{"start_frame": 10, "end_frame": 130, "lines": [text]}]
        out = shortfilm_post.refit_for_burn(cues)
        for previous, current in zip(out, out[1:]):
            self.assertLessEqual(previous["end_frame"], current["start_frame"])
        joined = " ".join(" ".join(cue["lines"]) for cue in out)
        self.assertEqual(joined.split(), text.split())

    def test_short_beat_stays_one_cue(self):
        cues = [{"start_frame": 0, "end_frame": 24, "lines": ["It filed for bankruptcy."]}]
        out = shortfilm_post.refit_for_burn(cues)
        self.assertEqual(len(out), 1)
        self.assertEqual(out[0]["lines"], ["It filed for bankruptcy."])


def _caption_run(base, width, height):
    base = Path(base)
    base.mkdir(parents=True, exist_ok=True)
    beats = [
        {"beat_id": "b1", "start_frame": 0, "end_frame": 48,
         "text": "In 1975 Steven Sasson built a strange machine.", "claim_id": "c1"},
        {"beat_id": "b2", "start_frame": 48, "end_frame": 96,
         "text": "It cost nine hundred ninety-eight million dollars.", "claim_id": "c2"},
    ]
    doc = {"schema": timeline.SCHEMA,
           "project": {"fps": 24, "fps_rational": [24, 1], "total_frames": 96},
           "beats": beats}
    (base / "episode.json").write_text(
        json.dumps({"width": width, "height": height, "fps": 24, "shots": []}),
        encoding="utf8")
    (base / "cinematic_timeline.json").write_text(json.dumps(doc), encoding="utf8")
    (base / "script.json").write_text(
        json.dumps({"beats": [{"beat_id": b["beat_id"], "text": b["text"]} for b in beats]}),
        encoding="utf8")
    return base, doc


class ProfileAndCaptionTests(unittest.TestCase):
    def test_portrait_and_landscape_caption_profiles(self):
        for width, height, font_px, margin in ((1080, 1920, "54", "220"),
                                                (1920, 1080, "42", "48")):
            with tempfile.TemporaryDirectory() as tmp:
                run, _doc = _caption_run(tmp, width, height)
                info = shortfilm_post.build_captions(run)
                self.assertEqual(info["profile"]["width"], width)
                self.assertEqual(info["profile"]["height"], height)
                ass = (run / "subtitles.ass").read_text(encoding="utf8")
                self.assertIn(f"PlayResX: {width}", ass)
                self.assertIn(f"PlayResY: {height}", ass)
                style = next(line for line in ass.splitlines()
                             if line.startswith("Style: Default,")).split(",")
                self.assertEqual(style[2], font_px)
                self.assertEqual(style[21], margin)
                self.assertEqual(shortfilm_post.profile_errors(ass, width, height), [])

    def test_landscape_profile_rejects_portrait_ass(self):
        with tempfile.TemporaryDirectory() as tmp:
            portrait, _ = _caption_run(Path(tmp) / "portrait", 1080, 1920)
            shortfilm_post.build_captions(portrait)
            ass = (portrait / "subtitles.ass").read_text(encoding="utf8")
        with self.assertRaises(ValueError):
            shortfilm_post.validate_ass_profile(ass, 1920, 1080)

    def test_glyph_width_wrapping_is_width_driven(self):
        wide = " ".join(["WWWW"] * 14)
        narrow = " ".join(["iiii"] * 14)
        self.assertGreater(shortfilm_post.measure_text_width(wide, 42),
                           shortfilm_post.measure_text_width(narrow, 42))
        wide_out = shortfilm_post.refit_for_burn(
            [{"start_frame": 0, "end_frame": 240, "lines": [wide]}],
            max_width_px=240, font_px=42)
        narrow_out = shortfilm_post.refit_for_burn(
            [{"start_frame": 0, "end_frame": 240, "lines": [narrow]}],
            max_width_px=240, font_px=42)
        self.assertGreater(len(wide_out), len(narrow_out))
        for out, text in ((wide_out, wide), (narrow_out, narrow)):
            produced = []
            for cue in out:
                self.assertLessEqual(len(cue["lines"]), 2)
                for line in cue["lines"]:
                    self.assertLessEqual(
                        shortfilm_post.measure_text_width(line, 42), 240)
                    produced.extend(line.split())
            self.assertEqual(produced, text.split())

    def test_caption_validation_rejects_dropped_slipped_and_clipped_words(self):
        with tempfile.TemporaryDirectory() as tmp:
            run, doc = _caption_run(tmp, 1080, 1920)
            shortfilm_post.build_captions(run)
            clean = (run / "subtitles.ass").read_text(encoding="utf8")
        beats = doc["beats"]
        self.assertEqual(shortfilm_post.validate_ass_captions(clean, beats, beats), [])
        lines = [line for line in clean.splitlines() if line.startswith("Dialogue:")]
        dropped = "\n".join(clean.splitlines()[:-1]) + "\n"
        self.assertTrue(any("words differ" in error
                            for error in shortfilm_post.validate_ass_captions(dropped, beats, beats)))
        slipped = timeline.to_ass(
            [{"start_frame": 12, "end_frame": 48, "lines": [beats[0]["text"]]},
             {"start_frame": 48, "end_frame": 96, "lines": [beats[1]["text"]]}],
            [24, 1], width=1080, height=1920, margin_v=220)
        self.assertTrue(any("outside the approved beat boundaries" in error
                            for error in shortfilm_post.validate_ass_captions(slipped, beats, beats)))
        clipped = timeline.to_ass(
            [{"start_frame": 0, "end_frame": 48, "lines": ["In 1975 Steven Sasson built a."]},
             {"start_frame": 48, "end_frame": 96, "lines": [beats[1]["text"]]}],
            [24, 1], width=1080, height=1920, margin_v=220)
        self.assertTrue(any("words differ" in error
                            for error in shortfilm_post.validate_ass_captions(clipped, beats, beats)))
        split = timeline.to_ass(
            [{"start_frame": 0, "end_frame": 24, "lines": ["In 1975 Steven"]},
             {"start_frame": 24, "end_frame": 48, "lines": ["Sasson built a strange machine."]},
             {"start_frame": 48, "end_frame": 96, "lines": [beats[1]["text"]]}],
            [24, 1], width=1080, height=1920, margin_v=220)
        self.assertEqual(shortfilm_post.validate_ass_captions(split, beats, beats), [])
        self.assertGreaterEqual(len(lines), 2)


class ShotValidationTests(unittest.TestCase):
    def _episode(self, tmp, shots, width=1080, height=1920):
        run = Path(tmp)
        (run / "renders").mkdir(parents=True, exist_ok=True)
        for shot in shots:
            (run / "renders" / f"{shot['shot_id']}.mp4").write_bytes(b"video")
        (run / "episode.json").write_text(json.dumps({
            "width": width, "height": height, "fps": 24, "shots": shots}), encoding="utf8")
        return run

    def test_intervals_reject_gaps_overlaps_and_nonpositive(self):
        good = [{"shot_id": "s1", "start": 0, "end": 48},
                {"shot_id": "s2", "start": 48, "end": 96}]
        self.assertEqual(shortfilm_post.validate_shot_intervals(good), [])
        gap = [{"shot_id": "s1", "start": 0, "end": 48},
               {"shot_id": "s2", "start": 60, "end": 96}]
        self.assertTrue(shortfilm_post.validate_shot_intervals(gap))
        overlap = [{"shot_id": "s1", "start": 0, "end": 50},
                   {"shot_id": "s2", "start": 48, "end": 96}]
        self.assertTrue(shortfilm_post.validate_shot_intervals(overlap))
        self.assertTrue(shortfilm_post.validate_shot_intervals(
            [{"shot_id": "s1", "start": 4, "end": 4}]))

    def test_assemble_rejects_wrong_rate_or_raster_before_concat(self):
        shots = [{"shot_id": "s1", "start": 0, "end": 48}]
        for probe in ({"frames": 48, "width": 1080, "height": 1920, "fps": 25.0},
                      {"frames": 48, "width": 540, "height": 960, "fps": 24.0},
                      {"frames": 47, "width": 1080, "height": 1920, "fps": 24.0}):
            with tempfile.TemporaryDirectory() as tmp:
                run = self._episode(tmp, shots)
                with mock.patch.object(shortfilm_post, "_probe_shot", return_value=probe), \
                        mock.patch.object(shortfilm_post, "_concat") as concat:
                    with self.assertRaises(SystemExit):
                        shortfilm_post.assemble(run)
                    concat.assert_not_called()

    def test_assemble_rejects_gap_before_concat(self):
        shots = [{"shot_id": "s1", "start": 0, "end": 48},
                 {"shot_id": "s2", "start": 60, "end": 96}]
        with tempfile.TemporaryDirectory() as tmp:
            run = self._episode(tmp, shots)
            with mock.patch.object(shortfilm_post, "_probe_shot",
                                   return_value={"frames": 48, "width": 1080,
                                                 "height": 1920, "fps": 24.0}), \
                    mock.patch.object(shortfilm_post, "_concat") as concat:
                with self.assertRaises(SystemExit):
                    shortfilm_post.assemble(run)
                concat.assert_not_called()

    def test_assemble_dry_path_uses_narration_wav_by_default(self):
        shots = [{"shot_id": "s1", "start": 0, "end": 48}]
        with tempfile.TemporaryDirectory() as tmp:
            run = self._episode(tmp, shots)
            (run / "narration.wav").write_bytes(b"dry")
            (run / "subtitles.ass").write_text("", encoding="utf8")
            with mock.patch.object(shortfilm_post, "_probe_shot",
                                   return_value={"frames": 48, "width": 1080,
                                                 "height": 1920, "fps": 24.0}), \
                    mock.patch.object(shortfilm_post, "_concat"), \
                    mock.patch.object(shortfilm_post, "_loudnorm",
                                      return_value={"input_i": "-14.0"}) as loudnorm, \
                    mock.patch.object(shortfilm_post, "_ffmpeg"):
                result = shortfilm_post.assemble(run)
            self.assertEqual(result["total_frames"], 48)
            self.assertEqual(Path(loudnorm.call_args.args[0]), run / "narration.wav")


class SpeechAndSoundTests(unittest.TestCase):
    def test_speech_input_expands_names_dates_and_money_only_for_tts(self):
        original = "In 1975 Steven Sasson showed FY2011 $998 million."
        spoken = shortfilm_post.speech_input(original)
        self.assertIn("Sass-on", spoken)
        self.assertIn("nineteen seventy-five", spoken)
        self.assertIn("fiscal year twenty eleven", spoken)
        self.assertIn("nine hundred ninety-eight million dollars", spoken)
        self.assertEqual(original, "In 1975 Steven Sasson showed FY2011 $998 million.")

    def test_production_narration_defaults_to_kokoro_am_adam_092(self):
        calls = []

        def fake_build(run, piper=None, voice=None, **kwargs):
            calls.append((run, piper, voice, kwargs))
            return {"ok": True}

        with mock.patch.object(shortfilm_post, "build_narration", side_effect=fake_build):
            code = shortfilm_post.main(["shortfilm_post.py", "narration", "run=."])
        self.assertEqual(code, 0)
        _run, piper, voice, kwargs = calls[0]
        self.assertIsNone(piper)
        self.assertEqual(voice, "am_adam")
        self.assertEqual(kwargs["backend"], "kokoro")
        self.assertEqual(kwargs["speed"], 0.92)
        with mock.patch.object(shortfilm_post, "build_narration", side_effect=fake_build):
            code = shortfilm_post.main(["shortfilm_post.py", "narration", "run=.",
                                        "backend=piper", "piper=piper.exe", "voice=ryan"])
        self.assertEqual(code, 0)
        _run, piper, voice, kwargs = calls[1]
        self.assertEqual(piper, "piper.exe")
        self.assertEqual(voice, "ryan")
        self.assertEqual(kwargs["backend"], "piper")

    def test_bed_masking_number_is_rejected(self):
        self.assertTrue(shortfilm_post.validate_mix_levels(-14.0, -5.0))
        self.assertTrue(shortfilm_post.validate_mix_levels(-14.0, -40.0, duck_db=10))
        self.assertEqual(shortfilm_post.validate_mix_levels(-14.0, -40.0), [])
        events = [{"path": "bed.wav", "start": 0, "gain_db": -6, "role": "bed",
                   "cleared": True}]
        with self.assertRaises(ValueError):
            shortfilm_post.mix_filter_graph(events)
        uncleared = [{"path": "bed.wav", "start": 0, "gain_db": -24, "role": "bed"}]
        with self.assertRaises(ValueError):
            shortfilm_post.mix_filter_graph(uncleared)

    def test_mix_filter_uses_48k_atrim_sample_delay_and_ducking(self):
        events = [
            {"path": "bed.wav", "start": 0.0, "end": 2.0, "gain_db": -24,
             "trim_db": -30.0, "role": "bed", "cleared": True},
            {"path": "cue.wav", "start": 0.5, "end": 0.75, "gain_db": 0,
             "role": "cue", "cleared": True},
        ]
        graph = shortfilm_post.mix_filter_graph(
            events, speech_level_db=-14.0, duck_db=6.0)
        self.assertIn("aresample=48000", graph)
        self.assertIn("atrim=start=0.000:end=2.000", graph)
        self.assertIn("adelay=24000S:all=1", graph)
        self.assertIn("volume=-30.0dB", graph)
        self.assertIn("threshold=-26.0dB:ratio=2:attack=20:release=250", graph)
        self.assertIn("amix=inputs=3:normalize=0:duration=first", graph)
        softer = shortfilm_post.mix_filter_graph(
            events, speech_level_db=-14.0, duck_db=3.0)
        self.assertIn("threshold=-20.0dB:ratio=2", softer)
        missing_trim = [dict(events[0])]
        missing_trim[0].pop("trim_db")
        with self.assertRaises(ValueError):
            shortfilm_post.mix_filter_graph(missing_trim)

    def test_cli_mix_and_assembled_mix_are_reachable(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            (run / "timing.json").write_text(json.dumps({"frames": 48}), encoding="utf8")
            events_path = run / "events.json"
            events_path.write_text(json.dumps([{"path": "bed.wav", "cleared": True,
                                                "role": "bed", "start": 0, "gain_db": -30}]),
                                   encoding="utf8")
            fake = {"aac": run / "narration_mix.m4a",
                    "normalized": run / "narration_mix_norm.wav",
                    "raw": run / "narration_mix_raw.wav",
                    "levels": {"speech_db": -14.0, "beds": []}, "filter": "amix"}
            with mock.patch.object(shortfilm_post, "mix_sound", return_value=fake) as mixer:
                code = shortfilm_post.main([
                    "shortfilm_post.py", "mix", f"run={run}",
                    f"events={events_path}", "duck_db=6"])
            self.assertEqual(code, 0)
            mixer.assert_called_once()
            self.assertEqual(mixer.call_args.args[0].resolve(), run.resolve())
            (run / "episode.json").write_text(
                json.dumps({"width": 1080, "height": 1920, "fps": 24,
                            "shots": [{"shot_id": "s1", "start": 0, "end": 48}]}),
                encoding="utf8")
            (run / "renders").mkdir()
            (run / "renders" / "s1.mp4").write_bytes(b"video")
            (run / "narration.wav").write_bytes(b"dry")
            (run / "narration_mix_norm.wav").write_bytes(b"mix")
            with mock.patch.object(shortfilm_post, "_probe_shot",
                                   return_value={"frames": 48, "width": 1080,
                                                 "height": 1920, "fps": 24.0}), \
                    mock.patch.object(shortfilm_post, "_concat"), \
                    mock.patch.object(shortfilm_post, "_loudnorm",
                                      return_value={"input_i": "-14.0"}) as loudnorm, \
                    mock.patch.object(shortfilm_post, "_ffmpeg"):
                code = shortfilm_post.main([
                    "shortfilm_post.py", "assemble", f"run={run}", "mix=1"])
            self.assertEqual(code, 0)
            self.assertEqual(Path(loudnorm.call_args.args[0]).resolve(),
                             (run / "narration_mix_norm.wav").resolve())

    def test_mix_sound_requires_timing_lock(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(SystemExit):
                shortfilm_post.mix_sound(tmp, [])

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"),
                         "ffmpeg/ffprobe not installed")
    def test_optional_cleared_mix_normalizes_and_verifies_aac(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            (run / "timing.json").write_text(json.dumps({"frames": 48}), encoding="utf8")
            shortfilm_post._ffmpeg("-f", "lavfi", "-i", "sine=frequency=220:duration=1.2",
                                   "-ar", "48000", "-ac", "1", run / "narration.wav")
            shortfilm_post._ffmpeg("-f", "lavfi", "-i",
                                   "sine=frequency=110:duration=1.0,volume=0.03",
                                   "-ar", "48000", "-ac", "1", run / "bed.wav")
            shortfilm_post._ffmpeg("-f", "lavfi", "-i", "sine=frequency=880:duration=0.2",
                                   "-ar", "48000", "-ac", "1", run / "cue.wav")
            events = [
                {"path": run / "bed.wav", "start": 0.0, "end": 1.2, "gain_db": -30,
                 "role": "bed", "cleared": True},
                {"path": run / "cue.wav", "start": 0.4, "end": 0.6, "gain_db": 0,
                 "role": "cue", "cleared": True},
            ]
            result = shortfilm_post.mix_sound(run, events)
            self.assertTrue(result["aac"].exists())
            self.assertTrue(shortfilm_post.verify_aac_decode(result["aac"]))
            self.assertIn("normalize=0", result["filter"])
            self.assertLessEqual(result["levels"]["beds"][0]["target_relative_db"], -18.0)
            self.assertIn("trim_db", result["levels"]["beds"][0])

    def test_inspect_decoded_burn_requires_assets(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(SystemExit):
                shortfilm_post.inspect_decoded_burn(tmp)


if __name__ == "__main__":
    unittest.main()
