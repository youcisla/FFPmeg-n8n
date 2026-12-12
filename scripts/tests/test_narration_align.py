import sys
import tempfile
import unittest
import wave
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
import narration_align  # noqa: E402


def word(text, start, end=None, probability=0.9):
    return {
        "word": text,
        "start": start,
        "end": end if end is not None else start + 0.25,
        "probability": probability,
    }


class AlignTests(unittest.TestCase):
    def test_identical_lists_all_match(self):
        script = ["one", "two", "three"]
        transcript = [word(" one", 0.0), word(" two", 0.5), word(" three", 1.0)]
        result = narration_align.align_words(script, transcript)
        self.assertEqual([r["status"] for r in result["words"]], ["match"] * 3)
        self.assertEqual(result["matched_fraction"], 1.0)
        self.assertEqual(result["matched_count"], 3)
        self.assertEqual(result["extra_count"], 0)
        self.assertEqual(result["words"][1]["start_frame"], 12)

    def test_one_substitution(self):
        script = ["one", "two", "three"]
        transcript = [word(" one", 0.0), word(" too", 0.5), word(" three", 1.0)]
        result = narration_align.align_words(script, transcript)
        statuses = [r["status"] for r in result["words"]]
        self.assertEqual(statuses, ["match", "mismatch", "match"])
        self.assertEqual(result["mismatch_count"], 1)
        self.assertEqual(result["substituted"][0]["script_word"], "two")
        self.assertEqual(result["substituted"][0]["transcript_word"], "too")
        self.assertEqual(result["matched_count"], 2)

    def test_one_missing_word(self):
        script = ["one", "two", "three"]
        transcript = [word(" one", 0.0), word(" three", 1.0)]
        result = narration_align.align_words(script, transcript)
        self.assertEqual(
            [r["status"] for r in result["words"]], ["match", "missing", "match"]
        )
        missing = result["missing"][0]
        self.assertEqual(missing["script_word"], "two")
        self.assertIsNone(missing["start"])
        self.assertIsNone(missing["start_frame"])
        self.assertEqual(result["missing_count"], 1)

    def test_one_inserted_word(self):
        script = ["one", "three"]
        transcript = [word(" one", 0.0), word(" two", 0.5), word(" three", 1.0)]
        result = narration_align.align_words(script, transcript)
        self.assertEqual([r["status"] for r in result["words"]], ["match", "match"])
        self.assertEqual(result["extra_count"], 1)
        self.assertEqual(result["extra"][0]["transcript_word"], "two")
        self.assertEqual(result["extra"][0]["start_frame"], 12)
        self.assertEqual(result["matched_fraction"], 1.0)

    def test_punctuation_and_case_normalization(self):
        script = ["In", "1985,", "Blockbuster,", "store."]
        transcript = [word(" in", 0.0), word(" 1985", 0.2), word(" blockbuster", 0.4), word(" store", 0.6)]
        result = narration_align.align_words(script, transcript)
        self.assertEqual([r["status"] for r in result["words"]], ["match"] * 4)
        self.assertEqual(result["matched_fraction"], 1.0)

    def test_uncertain_word_keeps_timing(self):
        script = ["one", "two"]
        transcript = [word(" one", 0.0, probability=0.2), word(" two", 0.5)]
        result = narration_align.align_words(script, transcript, threshold=0.5)
        self.assertEqual(result["words"][0]["status"], "uncertain")
        self.assertEqual(result["words"][0]["start_frame"], 0)
        self.assertEqual(result["matched_count"], 1)

    def test_empty_input(self):
        result = narration_align.align_words([], [])
        self.assertEqual(result["script_word_count"], 0)
        self.assertEqual(result["transcript_word_count"], 0)
        self.assertEqual(result["matched_fraction"], 0.0)
        self.assertEqual(result["words"], [])
        self.assertEqual(result["extra"], [])


class ReadWavTests(unittest.TestCase):
    def test_reads_pcm16_as_float32(self):
        handle = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
        path = handle.name
        handle.close()
        try:
            with wave.open(path, "wb") as writer:
                writer.setnchannels(1)
                writer.setsampwidth(2)
                writer.setframerate(16000)
                writer.writeframes(b"\x00\x00\x00\x40\x00\xc0")
            audio = narration_align.read_wav_float32(path)
            self.assertEqual(audio.dtype.name, "float32")
            self.assertEqual(audio.tolist(), [0.0, 0.5, -0.5])
        finally:
            Path(path).unlink()


class ParseScriptTests(unittest.TestCase):
    def test_uses_narration_lines(self):
        text = "Intro line\nNarration: Hello there.\nVisual: ignore me\n"
        self.assertEqual(narration_align.parse_script(text), ["Hello", "there."])


if __name__ == "__main__":
    unittest.main()
