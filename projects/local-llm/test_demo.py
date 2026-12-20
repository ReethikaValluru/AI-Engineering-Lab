import unittest

from demo import run_pipeline


class PipelineTest(unittest.TestCase):
    def test_contract(self) -> None:
        result = run_pipeline(["hello"])
        self.assertGreater(result["tokens_per_second"], 0)

    def test_empty_batch_has_no_serving_activity(self) -> None:
        result = run_pipeline([])
        self.assertEqual(result["batch_size"], 0)
        self.assertEqual(result["input_tokens"], 0)
        self.assertEqual(result["tokens_per_second"], 0.0)
        self.assertEqual(result["kv_cache_utilization"], 0.0)
        self.assertIsNone(result["ttft_ms"])


if __name__ == "__main__":
    unittest.main()
