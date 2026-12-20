import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).parents[1] / "examples"


def load(filename: str):
    spec = importlib.util.spec_from_file_location(filename, ROOT / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader
    spec.loader.exec_module(module)
    return module


class LearningSeriesTests(unittest.TestCase):
    def test_learned_rule(self):
        module = load("01_rules_vs_learning.py")
        examples = [(10, "jacket"), (16, "jacket"), (22, "no_jacket")]
        self.assertEqual(module.learning_robot(12, examples), "wear a jacket")

    def test_classifier(self):
        module = load("02_tiny_classifier.py")
        self.assertEqual(module.predict(0.85, 0.60)["prediction"], "apple")

    def test_similarity(self):
        module = load("03_similarity_machine.py")
        self.assertEqual(module.recommend(0.8, 1.0, 0.2)[0][0], "board_game")

    def test_generator_is_deterministic(self):
        module = load("04_tiny_text_generator.py")
        model = module.learn_pairs(["ai helps people", "people check answers"])
        self.assertEqual(module.generate(model, seed=3), module.generate(model, seed=3))

    def test_audit_blocks_missing_control(self):
        module = load("05_responsible_ai_audit.py")
        self.assertFalse(module.audit({"privacy": True})["ready"])

    def test_recommendation_variety(self):
        module = load("06_book_recommendations.py")
        interests = {"space", "mystery"}
        ordinary = module.recommend(interests, limit=2)
        varied = module.recommend(interests, limit=2, diverse=True)
        self.assertEqual([x["title"] for x in ordinary], ["Moon Mystery", "Rocket Riddle"])
        self.assertEqual([x["title"] for x in varied], ["Moon Mystery", "Star Map"])
        self.assertEqual(varied[1]["matched_tags"], ["space"])

    def test_recommendation_excludes_seen_and_irrelevant(self):
        module = load("06_book_recommendations.py")
        results = module.recommend({"space"}, {"Moon Mystery"}, limit=10, diverse=True)
        self.assertEqual({x["title"] for x in results}, {"Rocket Riddle", "Star Map"})
        self.assertTrue(all(x["score"] > 0 for x in results))

    def test_recommendation_empty_and_limits(self):
        module = load("06_book_recommendations.py")
        self.assertEqual(module.recommend(set()), [])
        self.assertEqual(module.recommend({"space"}, limit=0), [])
        with self.assertRaises(ValueError):
            module.recommend({"space"}, limit=-1)


if __name__ == "__main__":
    unittest.main()
