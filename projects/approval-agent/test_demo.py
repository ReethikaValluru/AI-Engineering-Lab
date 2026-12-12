import unittest

from demo import run_pipeline


class PipelineTest(unittest.TestCase):
    def test_contract(self) -> None:
        result = run_pipeline("issue refund")
        self.assertEqual(result["state"], "awaiting_approval")

    def test_checkpoint_is_reproducible_for_same_proposal(self) -> None:
        first = run_pipeline("Prepare refund for order 481")
        second = run_pipeline("Prepare refund for order 481")
        self.assertEqual(first["checkpoint"], second["checkpoint"])
        self.assertFalse(first["side_effect_executed"])

    def test_changed_proposal_has_different_checkpoint(self) -> None:
        first = run_pipeline("Prepare refund for order 481")
        second = run_pipeline("Prepare refund for order 482")
        self.assertNotEqual(first["checkpoint"], second["checkpoint"])
        self.assertEqual(second["state"], "awaiting_approval")


if __name__ == "__main__":
    unittest.main()
