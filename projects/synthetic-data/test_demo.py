import unittest

from demo import run_pipeline
from severity_audit import audit_severity


class PipelineTest(unittest.TestCase):
    def test_contract(self) -> None:
        result = run_pipeline(3, 7)
        self.assertEqual(len(result["records"]), 3)


    def test_small_batch_reports_missing_severity(self) -> None:
        result = audit_severity(run_pipeline(rows=2)["records"])
        self.assertEqual(result["missing_severities"], ["high"])
        self.assertEqual(result["severity_counts"], {"low": 1, "medium": 1, "high": 0})

    def test_balanced_batch_covers_every_severity(self) -> None:
        result = audit_severity(run_pipeline(rows=6)["records"])
        self.assertEqual(result["missing_severities"], [])
        self.assertEqual(result["severity_counts"], {"low": 2, "medium": 2, "high": 2})

    def test_invalid_severities_count_towards_total(self) -> None:
        result = audit_severity([{"severity": "low"}, {}, {"severity": []}, {"severity": "other"}])
        self.assertEqual(result["invalid_rows"], 3)
        self.assertEqual(sum(result["severity_counts"].values()) + result["invalid_rows"], 4)

    def test_empty_batch_has_no_severity_coverage(self) -> None:
        result = audit_severity([])
        self.assertEqual(result["missing_severities"], ["low", "medium", "high"])
        self.assertEqual(result["total_rows"], 0)


if __name__ == "__main__":
    unittest.main()
