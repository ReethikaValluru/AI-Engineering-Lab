import unittest

from demo import run_pipeline


class PipelineTest(unittest.TestCase):
    def test_contract(self) -> None:
        result = run_pipeline("firmware upgrade bios")
        self.assertEqual(result["label"], "firmware_upgrade")

    def test_punctuation_keeps_keyword_matches(self) -> None:
        self.assertEqual(run_pipeline("Firmware, upgrade.")["label"], "firmware_upgrade")

    def test_no_match_requires_review(self) -> None:
        result = run_pipeline("Please call me")
        self.assertEqual(result["label"], "needs_review")
        self.assertEqual(result["candidate_labels"], [])
        self.assertEqual(result["confidence"], 0.0)

    def test_tie_reports_both_candidates(self) -> None:
        result = run_pipeline("disk, ethernet")
        self.assertEqual(result["label"], "needs_review")
        self.assertCountEqual(result["candidate_labels"], ["storage_controller_failure", "network_fault"])


if __name__ == "__main__":
    unittest.main()
