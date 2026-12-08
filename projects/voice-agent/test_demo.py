import unittest

from demo import run_pipeline


class PipelineTest(unittest.TestCase):
    def test_contract(self) -> None:
        result = run_pipeline("weather tomorrow")
        self.assertTrue(result["sla_met"])

    def test_weather_intent_requires_a_whole_word(self) -> None:
        for transcript, expected in [
            ("Weather?", "weather_lookup"),
            ("Check the WEATHER, please.", "weather_lookup"),
            ("The fence is weatherproof.", "general_response"),
            ("", "general_response"),
        ]:
            with self.subTest(transcript=transcript):
                self.assertEqual(run_pipeline(transcript)["intent"], expected)


if __name__ == "__main__":
    unittest.main()
