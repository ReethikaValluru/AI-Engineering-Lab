"""Gradio interface for the DocFusion table-grouping demo."""

from __future__ import annotations

import re


def parse_document(document: str) -> dict:
    pages = document.split("\f")
    tables = []
    text_blocks = []
    reading_order = []
    for page_number, page in enumerate(pages, start=1):
        pending = []

        def flush() -> None:
            if len(pending) >= 2 and len({len(row[1]) for row in pending}) == 1:
                meaningful = [row for row in pending if not all(re.fullmatch(r":?-{3,}:?", c.replace(" ", "")) for c in row[1])]
                if len(meaningful) >= 2:
                    table_id = f"p{page_number}-table-{meaningful[0][0]}"
                    tables.append({"id": table_id, "page": page_number, "headers": meaningful[0][1], "rows": [row[1] for row in meaningful[1:]]})
                    reading_order.append(table_id)
                    pending.clear()
                    return
            for line_number, _, raw in pending:
                block_id = f"p{page_number}-text-{line_number}"
                text_blocks.append({"id": block_id, "text": raw})
                reading_order.append(block_id)
            pending.clear()

        for line_number, raw in enumerate(page.splitlines(), start=1):
            stripped = raw.strip()
            if not stripped:
                flush()
                continue
            if stripped.count("|") >= 2:
                cells = [cell.strip() for cell in stripped.strip("|").split("|")]
                if pending and len(cells) != len(pending[0][1]):
                    flush()
                pending.append((line_number, cells, stripped))
            else:
                flush()
                block_id = f"p{page_number}-text-{line_number}"
                text_blocks.append({"id": block_id, "text": stripped})
                reading_order.append(block_id)
        flush()
    return {"pages": len(pages), "text_blocks": text_blocks, "tables": tables, "reading_order": reading_order}


def build_demo():
    import gradio as gr

    sample = "Invoice 4431\n| Item | Qty |\n|---|---:|\n| Bolts | 12 |\n| Nuts | 20 |\n\fApproved"
    with gr.Blocks(title="DocFusion Table Explorer") as demo:
        gr.Markdown("# DocFusion\nGroup Markdown rows into structured, page-aware tables.")
        document = gr.Textbox(value=sample, lines=10, label="Synthetic document (form feed starts a new page)")
        output = gr.JSON(label="Parsed layout")
        gr.Button("Parse document").click(parse_document, document, output)
    return demo


if __name__ == "__main__":
    build_demo().launch()
