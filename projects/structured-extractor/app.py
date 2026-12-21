"""Gradio interface for the SchemaForge synthetic invoice demo."""

from demo import run_pipeline


def build_app():
    import gradio as gr

    return gr.Interface(
        fn=run_pipeline,
        inputs=gr.Textbox(label="Synthetic invoice"),
        outputs=gr.JSON(label="Extraction result"),
        title="SchemaForge invoice amount check",
        examples=[["Invoice 4431 EUR 1,234.56"], ["Invoice 4432 USD 1,23"]],
        description="Try a made-up invoice with a valid or malformed amount.",
    )


if __name__ == "__main__":
    build_app().launch()
