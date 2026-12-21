import unittest

from demo import run_pipeline


class PipelineTest(unittest.TestCase):
    def test_contract(self) -> None:
        result = run_pipeline("Invoice 4431 EUR 819.40")
        self.assertTrue(result["valid"])

    def test_supported_amounts(self) -> None:
        for raw, expected in [("1,234.56", 1234.56), ("0", 0), ("20.5", 20.5)]:
            with self.subTest(raw=raw):
                result = run_pipeline(f"Invoice 4431 USD {raw}")
                self.assertTrue(result["valid"])
                self.assertEqual(result["fields"]["amount"], expected)

    def test_invalid_amounts_do_not_crash_or_parse_a_prefix(self) -> None:
        for raw in ["1,23", ".", "1.2.3", "12.345", "20oops", "-20", "1e10", "9" * 400]:
            with self.subTest(raw=raw):
                result = run_pipeline(f"Invoice 4431 USD {raw}")
                self.assertFalse(result["valid"])
                self.assertIsNone(result["fields"]["amount"])


if __name__ == "__main__":
    unittest.main()
