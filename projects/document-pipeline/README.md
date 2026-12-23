# DocFusion

**Document AI** reference implementation with deterministic, page-aware parsing and structured Markdown-table extraction.

## Improvement

The original demo counted every pipe-delimited row as a separate table. DocFusion now groups consecutive rows with matching column counts into one table block. It returns:

- headers and data rows;
- source page and starting line;
- stable block IDs in reading order;
- coverage based on represented non-empty source lines.

Isolated pipe-heavy text and mismatched rows remain text instead of becoming misleading tables.

## Working demo

```bash
python demo.py
python -m unittest -v test_demo.py
```

```python
from demo import run_pipeline

result = run_pipeline("| Item | Qty |\n|---|---:|\n| Bolts | 12 |")
assert result["tables"] == 1
assert result["table_blocks"][0]["rows"] == [["Bolts", "12"]]
```

## API contract

`run_pipeline(document: str) -> dict`

## Platform-ready examples

- [Kaggle notebook](kaggle/docfusion_table_grouping.ipynb): compares row counting with structured table grouping.
- [Hugging Face Space](hf_space/): Gradio interface for pasting a synthetic document and inspecting its layout.

These are reusable drafts until published to confirmed writable Kaggle and Hugging Face targets.

## Production hardening

Add escaped-pipe parsing, merged-cell support, OCR coordinates, confidence scores, schema inference, document-size limits, and adversarial layout tests before production use.
