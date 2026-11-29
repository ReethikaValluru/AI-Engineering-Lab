import unittest

from demo import run_pipeline


class PipelineTest(unittest.TestCase):
    def test_contract(self) -> None:
        result = run_pipeline([{"name":"x","latency_ms":10,"tokens":5}])
        self.assertTrue(result["trace_complete"])

    def test_p99_uses_nearest_rank(self) -> None:
        spans = [{"latency_ms": n} for n in range(100, 0, -1)]
        result = run_pipeline(spans)
        self.assertEqual(result["span_latency_p99_ms"], 99)
        self.assertEqual(result["latency_ms"], 5050)

    def test_p99_for_small_and_empty_samples(self) -> None:
        self.assertEqual(run_pipeline([{"latency_ms": 12}])["span_latency_p99_ms"], 12)
        self.assertIsNone(run_pipeline([])["span_latency_p99_ms"])


if __name__ == "__main__":
    unittest.main()
