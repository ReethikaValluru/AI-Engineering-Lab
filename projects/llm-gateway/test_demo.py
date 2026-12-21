import unittest

from demo import run_pipeline


class PipelineTest(unittest.TestCase):
    def test_contract(self) -> None:
        result = run_pipeline("reason")
        self.assertEqual(result["route"], "cloud-large")

    def test_fallback_respects_latency_budget(self) -> None:
        result = run_pipeline("chat", 500)
        self.assertEqual(result["route"], "local-8b")
        self.assertIsNone(result["fallback"])
        self.assertEqual(run_pipeline("chat", 760)["fallback"], "cloud-large")

    def test_no_eligible_model_returns_no_route(self) -> None:
        for task, budget in [("reason", 759), ("unknown", 800)]:
            with self.subTest(task=task, budget=budget):
                result = run_pipeline(task, budget)
                self.assertIsNone(result["route"])
                self.assertIsNone(result["fallback"])
                self.assertIsNone(result["estimated_cost_usd"])


if __name__ == "__main__":
    unittest.main()
