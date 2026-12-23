"""DocFusion: deterministic document-layout parsing reference."""

from __future__ import annotations

import re


def _table_cells(line: str) -> list[str] | None:
    stripped = line.strip()
    if stripped.count("|") < 2:
        return None
    cells = [cell.strip() for cell in stripped.strip("|").split("|")]
    return cells if len(cells) >= 2 else None


def _is_separator(cells: list[str]) -> bool:
    return all(re.fullmatch(r":?-{3,}:?", cell.replace(" ", "")) for cell in cells)


def run_pipeline(document: str) -> dict:
    """Parse text pages and group consecutive Markdown rows into tables."""
    if not isinstance(document, str):
        raise TypeError("document must be a string")

    pages = document.split("\f")
    blocks: list[dict] = []
    tables: list[dict] = []
    total_nonempty_lines = 0
    represented_lines = 0

    def add_text(page: int, line: int, text: str) -> None:
        nonlocal represented_lines
        block_id = f"p{page}-text-{line}"
        blocks.append({"id": block_id, "type": "text", "page": page, "line": line, "text": text})
        represented_lines += 1

    for page_number, page_text in enumerate(pages, start=1):
        pending: list[tuple[int, str, list[str]]] = []

        def flush_pending() -> None:
            nonlocal represented_lines
            if not pending:
                return
            column_count = len(pending[0][2])
            if len(pending) < 2 or any(len(item[2]) != column_count for item in pending):
                for line_number, raw, _ in pending:
                    add_text(page_number, line_number, raw)
                pending.clear()
                return

            meaningful = [item for item in pending if not _is_separator(item[2])]
            if len(meaningful) < 2:
                for line_number, raw, _ in pending:
                    add_text(page_number, line_number, raw)
                pending.clear()
                return

            first_line, _, headers = meaningful[0]
            rows = [cells for _, _, cells in meaningful[1:]]
            table_id = f"p{page_number}-table-{first_line}"
            table = {
                "id": table_id,
                "type": "table",
                "page": page_number,
                "line": first_line,
                "columns": column_count,
                "headers": headers,
                "rows": rows,
            }
            tables.append(table)
            blocks.append(table)
            represented_lines += len(pending)
            pending.clear()

        for line_number, raw_line in enumerate(page_text.splitlines(), start=1):
            stripped = raw_line.strip()
            if not stripped:
                flush_pending()
                continue
            total_nonempty_lines += 1
            cells = _table_cells(raw_line)
            if cells is None:
                flush_pending()
                add_text(page_number, line_number, stripped)
            elif pending and len(cells) != len(pending[0][2]):
                flush_pending()
                pending.append((line_number, stripped, cells))
            else:
                pending.append((line_number, stripped, cells))
        flush_pending()

    text_blocks = [block for block in blocks if block["type"] == "text"]
    coverage = represented_lines / total_nonempty_lines if total_nonempty_lines else 0.0
    return {
        "pages": len(pages),
        "text_blocks": len(text_blocks),
        "tables": len(tables),
        "table_blocks": tables,
        "reading_order": [block["id"] for block in blocks],
        "coverage": round(coverage, 4),
    }


if __name__ == "__main__":
    import json

    sample = "Invoice 4431\n| Item | Qty |\n|---|---:|\n| Bolts | 12 |\n| Nuts | 20 |\n\fApproved"
    print(json.dumps(run_pipeline(sample), indent=2))
