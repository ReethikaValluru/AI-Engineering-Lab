import random
import unittest

from demo import run_pipeline


class PipelineTest(unittest.TestCase):
    def test_contract(self) -> None:
        result = run_pipeline(3, 7)
        self.assertEqual(len(result["records"]), 3)

    def test_preserves_caller_random_state(self) -> None:
        state = random.getstate()
        try:
            run_pipeline(4, 7)
            self.assertEqual(random.getstate(), state)
        finally:
            random.setstate(state)

    def test_seeded_records_match_previous_sequence(self) -> None:
        baseline = random.Random(7)
        expected = [baseline.randint(80, 900) for _ in range(4)]
        result = run_pipeline(4, 7)
        self.assertEqual([record["latency_ms"] for record in result["records"]], expected)
        run_pipeline(4, 19)
        self.assertEqual(run_pipeline(4, 7), result)


if __name__ == "__main__":
    unittest.main()
