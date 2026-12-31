import unittest

from demo import run_pipeline
from scheduler import round_robin


class RoundRobinTest(unittest.TestCase):
    def test_short_queue_gets_a_turn_before_the_long_queue_drains(self):
        queues = {"A": ["A1", "A2", "A3"], "empty": [], "B": ["B1", "B2"]}
        scheduled = round_robin(queues)
        self.assertEqual([next(scheduled), next(scheduled)], [("A", "A1"), ("B", "B1")])
        self.assertEqual(list(scheduled), [("A", "A2"), ("B", "B2"), ("A", "A3")])
        self.assertEqual(queues, {"A": ["A1", "A2", "A3"], "empty": [], "B": ["B1", "B2"]})

    def test_empty_snapshot_yields_no_requests(self):
        self.assertEqual(list(round_robin({"A": [], "B": []})), [])


class PipelineTest(unittest.TestCase):
    def test_contract(self) -> None:
        result = run_pipeline(["hello"])
        self.assertGreater(result["tokens_per_second"], 0)


if __name__ == "__main__":
    unittest.main()
