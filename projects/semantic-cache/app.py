"""Explore cache ranking and thresholds in a Gradio Space."""

from demo import run_pipeline


if __name__ == "__main__":
    import gradio as gr

    gr.Interface(
        fn=run_pipeline,
        inputs=[
            gr.Textbox(label="Query"),
            gr.Slider(0, 1, step=0.01, value=0.72, label="Similarity threshold"),
        ],
        outputs=gr.JSON(label="Cache result"),
        examples=[["Billing invoice download?", 0.72], ["download invoice", 0.5],
                  ["download invoice", 0.72], ["shipping address", 0.0]],
        title="SemanticCache",
        description="Compare cached answers using token overlap and a similarity threshold.",
    ).launch()
