import unittest

from demo import run_pipeline


class PipelineTest(unittest.TestCase):
    def test_groups_table_rows_into_one_table(self) -> None:
        result = run_pipeline("Title\n| Item | Qty |\n|---|---:|\n| Bolts | 12 |\n| Nuts | 20 |")
        self.assertEqual(result["tables"], 1)
        table = result["table_blocks"][0]
        self.assertEqual(table["headers"], ["Item", "Qty"])
        self.assertEqual(table["rows"], [["Bolts", "12"], ["Nuts", "20"]])
        self.assertEqual(result["coverage"], 1.0)

    def test_preserves_page_aware_reading_order(self) -> None:
        result = run_pipeline("Intro\n| A | B |\n|---|---|\n| 1 | 2 |\nAfter\fNext page")
        self.assertEqual(
            result["reading_order"],
            ["p1-text-1", "p1-table-2", "p1-text-5", "p2-text-1"],
        )
        self.assertEqual(result["pages"], 2)

    def test_single_pipe_row_remains_text(self) -> None:
        result = run_pipeline("Use A | B | C as a note")
        self.assertEqual(result["tables"], 0)
        self.assertEqual(result["text_blocks"], 1)

    def test_mismatched_columns_do_not_form_one_table(self) -> None:
        result = run_pipeline("| A | B |\n| 1 | 2 | 3 |")
        self.assertEqual(result["tables"], 0)
        self.assertEqual(result["text_blocks"], 2)

    def test_empty_document_has_zero_coverage(self) -> None:
        result = run_pipeline("")
        self.assertEqual(result["pages"], 1)
        self.assertEqual(result["coverage"], 0.0)

    def test_rejects_non_string_documents(self) -> None:
        with self.assertRaises(TypeError):
            run_pipeline(None)  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
