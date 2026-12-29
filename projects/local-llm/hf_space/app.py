"""Compare active and queued prompts with a simulated LocalServe batch."""

from demo import run_pipeline


def estimate_batch(memory_gb: int) -> dict:
    prompts = ["a" * 400, "b" * 800, "c" * 3200]
    return run_pipeline(prompts, gpu_memory_gb=int(memory_gb))


if __name__ == "__main__":
    import gradio as gr

    gr.Interface(
        fn=estimate_batch,
        inputs=gr.Slider(4, 24, step=4, value=8, label="Simulated GPU memory (GB)"),
        outputs=gr.JSON(label="Batch and cache estimates"),
        examples=[[8], [12]],
        title="LocalServe Batch Capacity",
        description="Move the slider to see when three fictional prompts fit in one batch.",
    ).launch()
