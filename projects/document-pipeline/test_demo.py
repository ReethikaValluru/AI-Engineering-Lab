import unittest

from demo import run_pipeline


class PipelineTest(unittest.TestCase):
    def test_contract(self) -> None:
        result = run_pipeline("A\n\fB")
        self.assertEqual(result["pages"], 2)

    def test_blocks_track_original_page_and_line(self) -> None:
        result = run_pipeline(" Title \r\n\r\n|A|B|\f\f\n Last ")
        self.assertEqual(result["pages"], 3)
        self.assertEqual(result["tables"], 1)
        self.assertEqual(result["text_blocks"], 3)
        self.assertEqual(
            [result["blocks"][index] for index in result["reading_order"]],
            [
                {"page": 1, "line": 1, "text": "Title"},
                {"page": 1, "line": 3, "text": "|A|B|"},
                {"page": 3, "line": 2, "text": "Last"},
            ],
        )

    def test_blank_document_has_no_blocks(self) -> None:
        result = run_pipeline(" \n\f ")
        self.assertEqual(result["pages"], 2)
        self.assertEqual(result["blocks"], [])
        self.assertEqual(result["reading_order"], [])
        self.assertEqual(result["coverage"], 0.0)


if __name__ == "__main__":
    unittest.main()
