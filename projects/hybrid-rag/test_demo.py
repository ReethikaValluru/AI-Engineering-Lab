import unittest

from demo import run_pipeline


class PipelineTest(unittest.TestCase):
    def test_contract(self) -> None:
        result = run_pipeline("records retained years")
        self.assertTrue(result["citations"])

    def test_only_the_answer_source_is_cited(self) -> None:
        result = run_pipeline("customer records retained years backups")
        self.assertEqual(result["retrieved"], 2)
        self.assertEqual(result["answer"], "Customer records are retained for seven years.")
        self.assertEqual(result["citations"], ["policy.pdf#p12"])

    def test_abstention_has_no_citations(self) -> None:
        result = run_pipeline("cafeteria menu")
        self.assertEqual(result["retrieved"], 0)
        self.assertEqual(result["answer"], "Insufficient evidence.")
        self.assertEqual(result["citations"], [])


if __name__ == "__main__":
    unittest.main()
