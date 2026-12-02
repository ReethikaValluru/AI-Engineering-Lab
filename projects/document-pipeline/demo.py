"""DocFusion: deterministic executable reference pipeline."""

from __future__ import annotations

def run_pipeline(document: str) -> dict:
    pages = document.split("\f")
    tables = 0
    blocks = []
    for page_number, page in enumerate(pages, start=1):
        for line_number, line in enumerate(page.splitlines(), start=1):
            text = line.strip()
            if not text:
                continue
            tables += text.count("|") >= 2
            blocks.append({"page": page_number, "line": line_number, "text": text})

    return {
        "pages": len(pages),
        "text_blocks": len(blocks),
        "tables": tables,
        "reading_order": list(range(len(blocks))),
        "coverage": 1.0 if blocks else 0.0,
        "blocks": blocks,
    }


if __name__ == "__main__":
    import json
    sample = "Title\n|A|B|\n\fSecond page"
    print(json.dumps(run_pipeline(sample), indent=2))
