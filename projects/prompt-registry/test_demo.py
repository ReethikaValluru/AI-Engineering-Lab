import unittest

from demo import run_pipeline


class PipelineTest(unittest.TestCase):
    def test_contract(self) -> None:
        result = run_pipeline("support", "u1")
        self.assertTrue(result["artifact_hash"].startswith("sha256:"))

    def test_namespaced_key_keeps_prompt_body(self) -> None:
        plain = run_pipeline("support_reply", "user-42")
        namespaced = run_pipeline("support:reply", "user-42")
        self.assertEqual(namespaced["rendered"], "Respond concisely with verified evidence.")
        self.assertEqual(namespaced["rendered"], plain["rendered"])
        self.assertEqual(namespaced["cohort"], plain["cohort"])
        self.assertNotEqual(namespaced["artifact_hash"], plain["artifact_hash"])
        self.assertEqual(namespaced, run_pipeline("support:reply", "user-42"))


if __name__ == "__main__":
    unittest.main()
