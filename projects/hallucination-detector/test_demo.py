import unittest

from demo import run_pipeline


class PipelineTest(unittest.TestCase):
    def test_contract(self) -> None:
        result = run_pipeline("Warranty lasts five years.", "Warranty lasts five years.")
        self.assertEqual(result["decision"], "allow")

    def test_missing_decimal_requires_review(self) -> None:
        result = run_pipeline("Warranty lasts 2.5 years.", "Warranty lasts 1.5 years.")
        self.assertEqual(result["decision"], "verify")
        self.assertEqual(len(result["claims"]), 1)
        self.assertEqual(result["claims"][0]["missing_numbers"], ["2.5"])

    def test_matching_numbers_keep_existing_decision(self) -> None:
        result = run_pipeline("The discount is 20%.", "The discount is 20%.")
        self.assertEqual(result["decision"], "allow")
        self.assertEqual(result["claims"][0]["missing_numbers"], [])

    def test_percentage_and_plain_number_are_distinct(self) -> None:
        result = run_pipeline("The discount is 20%.", "The discount is 20 euros.")
        self.assertEqual(result["decision"], "verify")
        self.assertEqual(result["claims"][0]["missing_numbers"], ["20%"])


if __name__ == "__main__":
    unittest.main()
