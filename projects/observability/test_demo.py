import unittest

from demo import run_pipeline


class PipelineTest(unittest.TestCase):
    def test_contract(self) -> None:
        result = run_pipeline([{"name":"x","latency_ms":10,"tokens":5}])
        self.assertTrue(result["trace_complete"])


    def test_breakdown_groups_repeated_stages_and_retains_unnamed_spans(self) -> None:
        result = run_pipeline([
            {"name": "retrieval", "latency_ms": 80, "tokens": 2},
            {"name": "generation", "latency_ms": 500, "tokens": 240},
            {"name": " retrieval ", "latency_ms": 120, "status": "error"},
            {"latency_ms": 20},
            {"name": " ", "tokens": 3},
        ])
        self.assertEqual(result["stage_breakdown"], [
            {"name": "generation", "spans": 1, "latency_ms": 500, "tokens": 240, "errors": 0},
            {"name": "retrieval", "spans": 2, "latency_ms": 200, "tokens": 2, "errors": 1},
            {"name": None, "spans": 2, "latency_ms": 20, "tokens": 3, "errors": 0},
        ])
        for key in ("spans", "latency_ms", "tokens", "errors"):
            self.assertEqual(result[key], sum(s[key] for s in result["stage_breakdown"]))
        self.assertFalse(result["trace_complete"])

    def test_equal_latency_stages_sort_by_name(self) -> None:
        result = run_pipeline([{"name": "z"}, {"name": "a"}])
        self.assertEqual([s["name"] for s in result["stage_breakdown"]], ["a", "z"])

    def test_empty_trace_has_no_stages(self) -> None:
        self.assertEqual(run_pipeline([])["stage_breakdown"], [])


if __name__ == "__main__":
    unittest.main()
