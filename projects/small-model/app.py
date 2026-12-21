"""Gradio demo for synthetic ticket routing."""

from demo import run_pipeline


def build_app():
    import gradio as gr

    return gr.Interface(
        fn=run_pipeline,
        inputs=gr.Textbox(label="Synthetic ticket"),
        outputs=gr.JSON(label="Routing result"),
        examples=[["Firmware, upgrade."], ["disk, ethernet"], ["Please call me"]],
        title="NarrowTune ticket review",
        description="Compare a clear match, a tie, and a ticket with no matching keywords.",
    )


if __name__ == "__main__":
    build_app().launch()
