"""Compare synthetic voice transcripts in Gradio."""

from demo import run_pipeline


def build_app():
    import gradio as gr

    return gr.Interface(
        fn=run_pipeline,
        inputs=gr.Textbox(label="Synthetic transcript"),
        outputs=gr.JSON(label="Intent and simulated timings"),
        examples=[["Weather?"], ["The fence is weatherproof."]],
        title="VoxAgent transcript router",
    )


if __name__ == "__main__":
    build_app().launch()
