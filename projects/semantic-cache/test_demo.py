import unittest

from demo import run_pipeline


class PipelineTest(unittest.TestCase):
    def test_contract(self) -> None:
        result = run_pipeline("reset account password")
        self.assertTrue(result["hit"])


    def test_billing_entry_can_win(self) -> None:
        self.assertEqual(run_pipeline("Billing invoice download?")["response"],
                         "Open Billing > Invoices > Download.")

    def test_equal_scores_have_a_deterministic_winner(self) -> None:
        query = "reset account password download billing invoice"
        self.assertEqual(run_pipeline(query, threshold=0.5)["response"],
                         "Open Billing > Invoices > Download.")
        self.assertFalse(run_pipeline(query)["hit"])

    def test_zero_overlap_is_a_miss(self) -> None:
        for query in ("", "shipping address"):
            with self.subTest(query=query):
                self.assertFalse(run_pipeline(query, threshold=0)["hit"])


if __name__ == "__main__":
    unittest.main()
