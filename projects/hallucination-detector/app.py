"""Gradio demo for ClaimGuard's numeric evidence check."""

from demo import run_pipeline


def build_app():
    import gradio as gr

    return gr.Interface(
        fn=run_pipeline,
        inputs=[gr.Textbox(label="Answer"), gr.Textbox(label="Evidence")],
        outputs=gr.JSON(label="Review result"),
        title="ClaimGuard numeric evidence check",
        examples=[
            ["The warranty lasts 2.5 years.", "The warranty lasts 1.5 years."],
            ["The discount is 20%.", "The discount is 20%."],
        ],
    )


if __name__ == "__main__":
    build_app().launch()
