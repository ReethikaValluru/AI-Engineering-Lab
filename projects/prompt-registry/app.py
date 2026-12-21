"""Gradio demo for comparing a prompt key with the rendered text."""

from demo import run_pipeline


def inspect_prompt(name: str) -> dict:
    return run_pipeline(name, "synthetic-visitor")


def build_app():
    import gradio as gr

    return gr.Interface(
        fn=inspect_prompt,
        inputs=gr.Textbox(label="Prompt key"),
        outputs=gr.JSON(label="Registry result"),
        examples=[["support_reply"], ["support:reply"]],
        title="PromptRegistry key inspector",
    )


if __name__ == "__main__":
    build_app().launch()
