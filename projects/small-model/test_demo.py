import unittest

from benchmark import evaluate_tickets, score_predictions
from demo import run_pipeline


class BenchmarkTest(unittest.TestCase):
    def test_majority_accuracy_can_hide_a_complete_miss_on_the_rare_label(self) -> None:
        report = evaluate_tickets(9)
        baseline = report["majority_baseline"]
        self.assertEqual(baseline["accuracy"], 0.9)
        self.assertAlmostEqual(baseline["macro_f1"], 9 / 19)
        self.assertEqual(baseline["by_label"]["network_fault"], {"support": 1, "f1": 0.0})
        self.assertEqual(report["narrowtune"]["macro_f1"], 1.0)

    def test_prediction_only_label_counts_in_macro_f1(self) -> None:
        result = score_predictions(["network", "network"], ["network", "other"])
        self.assertEqual(result["by_label"]["other"], {"support": 0, "f1": 0.0})
        self.assertAlmostEqual(result["macro_f1"], 1 / 3)

    def test_rejects_empty_or_misaligned_labels(self) -> None:
        for expected, predicted in (([], []), (["network"], [])):
            with self.assertRaises(ValueError):
                score_predictions(expected, predicted)


class PipelineTest(unittest.TestCase):
    def test_contract(self) -> None:
        result = run_pipeline("firmware upgrade bios")
        self.assertEqual(result["label"], "firmware_upgrade")


if __name__ == "__main__":
    unittest.main()
