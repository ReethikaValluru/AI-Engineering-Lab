"""Gradio demo for comparing idle and active LocalServe batches."""

from demo import run_pipeline


def estimate_batch(text: str) -> dict:
    prompts = [line.strip() for line in text.splitlines() if line.strip()]
    return run_pipeline(prompts)


if __name__ == "__main__":
    import gradio as gr

    gr.Interface(
        fn=estimate_batch,
        inputs=gr.Textbox(lines=4, label="One synthetic prompt per line"),
        outputs=gr.JSON(label="Simulated serving metrics"),
        examples=[[""], ["Summarize the note.\nList the action items."]],
        title="LocalServe batch estimator",
    ).launch()
