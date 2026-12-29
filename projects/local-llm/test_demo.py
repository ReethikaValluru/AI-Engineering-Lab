import unittest

from demo import run_pipeline


class PipelineTest(unittest.TestCase):
    def test_contract(self) -> None:
        result = run_pipeline(["hello"])
        self.assertGreater(result["tokens_per_second"], 0)

    def test_queued_prompts_do_not_use_the_active_batch_cache(self) -> None:
        prompts = ["a" * 400, "b" * 800, "c" * 3200]
        small = run_pipeline(prompts, gpu_memory_gb=8)
        large = run_pipeline(prompts, gpu_memory_gb=12)

        self.assertEqual(small["input_tokens"], 1100)
        self.assertEqual(small["batch_size"], 2)
        self.assertEqual(small["queued_prompts"], 1)
        self.assertEqual(small["active_input_tokens"], 300)
        self.assertEqual(small["kv_cache_utilization"], 0.3)
        self.assertEqual(large["input_tokens"], 1100)
        self.assertEqual(large["queued_prompts"], 0)
        self.assertEqual(large["active_input_tokens"], 1100)
        self.assertEqual(large["kv_cache_utilization"], 0.95)


if __name__ == "__main__":
    unittest.main()
