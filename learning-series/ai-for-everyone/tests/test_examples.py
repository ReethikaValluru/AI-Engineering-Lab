import importlib.util
from pathlib import Path
import random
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

    def test_generator_greedy_uses_frequency_and_keeps_first_observed_ties(self):
        module = load("04_tiny_text_generator.py")
        model = module.learn_pairs(["we pack hats", "we pack books", "we pack books"])
        self.assertEqual(module.generate(model, strategy="greedy"), "we pack books")
        tied = module.learn_pairs(["we pack hats", "we pack books"])
        self.assertEqual(module.generate(tied, strategy="greedy"), "we pack hats")
        self.assertEqual(module.generate(model, strategy="greedy", limit=1), "we")

    def test_generator_sampling_keeps_global_random_state_untouched(self):
        module = load("04_tiny_text_generator.py")
        model = module.learn_pairs(["we pack hats", "we pack books", "we pack books"])
        state = random.getstate()
        try:
            self.assertEqual(module.generate(model, seed=0), "we pack hats")
            self.assertEqual(random.getstate(), state)
        finally:
            random.setstate(state)

    def test_generator_rejects_unknown_strategy(self):
        module = load("04_tiny_text_generator.py")
        with self.assertRaisesRegex(ValueError, "strategy"):
            module.generate({}, strategy="unknown")

    def test_audit_blocks_missing_control(self):
        module = load("05_responsible_ai_audit.py")
        self.assertFalse(module.audit({"privacy": True})["ready"])


if __name__ == "__main__":
    unittest.main()
