import math
import unittest

from demo import run_pipeline


class PipelineTest(unittest.TestCase):
    def test_healthy_candidate_passes(self) -> None:
        result = run_pipeline([0.90, 0.91, 0.89])
        self.assertEqual(result["release_gate"], "pass")
        self.assertEqual(result["reasons"], [])

    def test_tail_regression_blocks_good_average(self) -> None:
        result = run_pipeline([0.97, 0.97, 0.98, 0.65])
        self.assertGreater(result["candidate"], result["baseline"])
        self.assertEqual(result["release_gate"], "blocked")
        self.assertEqual(result["regression_indexes"], [3])
        self.assertIn("regression_budget_exceeded", result["reasons"])

    def test_regression_budget_can_be_configured(self) -> None:
        result = run_pipeline([0.97, 0.97, 0.98, 0.65], max_regressions=1)
        self.assertEqual(result["release_gate"], "pass")

    def test_mean_regression_still_blocks(self) -> None:
        result = run_pipeline([0.84, 0.85, 0.86], regression_threshold=0.0)
        self.assertEqual(result["release_gate"], "blocked")
        self.assertEqual(result["reasons"], ["mean_score_regressed"])

    def test_empty_scores_are_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "at least one score"):
            run_pipeline([])

    def test_non_finite_and_out_of_range_scores_are_rejected(self) -> None:
        for invalid in ([math.nan], [math.inf], [-0.1], [1.1]):
            with self.subTest(invalid=invalid):
                with self.assertRaises(ValueError):
                    run_pipeline(invalid)

    def test_boolean_is_not_treated_as_a_score(self) -> None:
        with self.assertRaises(TypeError):
            run_pipeline([True])

    def test_invalid_configuration_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            run_pipeline([0.9], max_regressions=-1)
        with self.assertRaises(ValueError):
            run_pipeline([0.9], allowed_mean_drop=1.1)


if __name__ == "__main__":
    unittest.main()
