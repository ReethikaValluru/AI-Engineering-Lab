"""TraceLens Space demo for synthetic span durations."""
from demo import run_pipeline


def evaluate(durations: str) -> dict:
    try:
        values = [int(value) for value in durations.split(",")] if durations.strip() else []
        if any(value < 0 for value in values):
            raise ValueError
    except ValueError:
        return {"error": "Enter comma-separated nonnegative integers in milliseconds."}
    return run_pipeline([{"name": f"span-{index}", "latency_ms": value}
                         for index, value in enumerate(values, start=1)])


if __name__ == "__main__":
    import gradio as gr

    gr.Interface(
        fn=evaluate,
        inputs=gr.Textbox(label="Span durations in milliseconds"),
        outputs=gr.JSON(label="Trace summary"),
        examples=[["10, 12, 14, 250"], ["10, 12, 14, 16"]],
        title="TraceLens",
        description="Compare the sum of span durations with the nearest-rank p99.",
    ).launch()
