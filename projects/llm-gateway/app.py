"""Gradio demo for testing the local routing catalogue."""

from demo import run_pipeline


def build_app():
    import gradio as gr

    return gr.Interface(
        fn=run_pipeline,
        inputs=[
            gr.Dropdown(["chat", "extract", "reason"], value="chat", label="Task"),
            gr.Slider(0, 1000, value=500, step=1, label="Latency budget (ms)"),
        ],
        outputs=gr.JSON(label="Routing decision"),
        title="RouteLLM budget explorer",
        examples=[["chat", 500], ["chat", 760], ["reason", 500]],
    )


if __name__ == "__main__":
    build_app().launch()
