import unittest

from demo import run_pipeline


class PipelineTest(unittest.TestCase):
    def test_spoken_request_completes_pipeline(self) -> None:
        result = run_pipeline("weather tomorrow")
        self.assertTrue(result["speech_detected"])
        self.assertEqual(result["status"], "completed")
        self.assertEqual(result["intent"], "weather_lookup")
        self.assertGreater(result["asr_ms"], 0)
        self.assertTrue(result["sla_met"])

    def test_silence_stops_after_voice_activity_detection(self) -> None:
        result = run_pipeline("")
        self.assertFalse(result["speech_detected"])
        self.assertEqual(result["status"], "silence")
        self.assertIsNone(result["intent"])
        self.assertEqual(result["total_ms"], result["vad_ms"])
        self.assertEqual(result["asr_ms"], 0)
        self.assertEqual(result["llm_ttft_ms"], 0)
        self.assertEqual(result["tts_ttfa_ms"], 0)
        self.assertFalse(result["barge_in"])

    def test_whitespace_is_silence(self) -> None:
        result = run_pipeline("  \n\t  ")
        self.assertEqual(result["transcript"], "")
        self.assertEqual(result["status"], "silence")


if __name__ == "__main__":
    unittest.main()
