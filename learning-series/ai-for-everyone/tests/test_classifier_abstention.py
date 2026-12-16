import unittest

from test_examples import load


classifier = load("02_tiny_classifier.py")


class ClassifierAbstentionTests(unittest.TestCase):
    def test_threshold_allows_a_known_match(self):
        self.assertEqual(classifier.predict(0.90, 0.65, minimum_similarity=1)["prediction"], "apple")

    def test_threshold_rejects_unfamiliar_input(self):
        result = classifier.predict(0.10, 0.10, minimum_similarity=0.8)
        self.assertEqual(result["prediction"], "unknown")
        self.assertLess(result["confidence"], 0.8)

    def test_threshold_uses_unrounded_score(self):
        result = classifier.predict(0.894, 0.65, minimum_similarity=0.995)
        self.assertEqual(result["confidence"], 0.99)
        self.assertEqual(result["prediction"], "unknown")
        result = classifier.predict(0.896, 0.65, minimum_similarity=0.998)
        self.assertEqual(result["confidence"], 1.0)
        self.assertEqual(result["prediction"], "unknown")

    def test_invalid_thresholds(self):
        for threshold in (-0.1, 1.1, float("nan")):
            with self.subTest(threshold=threshold), self.assertRaises(ValueError):
                classifier.predict(0.90, 0.65, minimum_similarity=threshold)
