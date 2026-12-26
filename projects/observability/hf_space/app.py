"""Explore synthetic traces with the TraceLens demo."""

from demo import run_pipeline

EXAMPLES = {
    "Slow generation": [
        {"name": "retrieval", "latency_ms": 80},
        {"name": "generation", "latency_ms": 500, "tokens": 240},
    ],
    "Retrieval retry": [
        {"name": "retrieval", "latency_ms": 80, "status": "error"},
        {"name": "retrieval", "latency_ms": 120},
        {"name": "generation", "latency_ms": 100, "tokens": 80},
        {"latency_ms": 20},
    ],
}


def show_trace(example: str) -> dict:
    return run_pipeline(EXAMPLES[example])


if __name__ == "__main__":
    import gradio as gr

    gr.Interface(
        fn=show_trace,
        inputs=gr.Dropdown(list(EXAMPLES), value="Slow generation", label="Synthetic trace"),
        outputs=gr.JSON(label="Trace summary"),
        title="TraceLens Stage Breakdown",
        description="Compare elapsed span time, tokens, and errors across stages.",
    ).launch()
