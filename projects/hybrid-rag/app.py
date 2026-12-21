"""CiteRAG demo for Hugging Face Spaces."""

from demo import run_pipeline


if __name__ == "__main__":
    import gradio as gr

    gr.Interface(
        fn=run_pipeline,
        inputs=gr.Textbox(label="Query"),
        outputs=gr.JSON(label="Answer and citations"),
        examples=[["customer records retained years backups"], ["cafeteria menu"]],
        title="CiteRAG",
        description="Ask a question using a fixed set of synthetic documents.",
    ).launch()
