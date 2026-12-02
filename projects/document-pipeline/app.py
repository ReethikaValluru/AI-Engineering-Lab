"""Gradio interface for inspecting synthetic document source locations."""

from demo import run_pipeline


def parse_pages(text: str) -> dict:
    """Translate a visible page separator into the parser's form feed."""
    return run_pipeline(text.replace("\n--- PAGE ---\n", "\f"))


def build_app():
    import gradio as gr

    return gr.Interface(
        fn=parse_pages,
        inputs=gr.Textbox(lines=6, label="Synthetic document text"),
        outputs=gr.JSON(label="Blocks and source locations"),
        title="DocFusion source locations",
        description="Put --- PAGE --- on its own line to start a new page.",
        examples=[["Cover\n\n|A|B|\n--- PAGE ---\n\nAppendix"]],
    )


if __name__ == "__main__":
    build_app().launch()
