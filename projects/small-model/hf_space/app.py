"""Compare NarrowTune benchmark results as the ticket mix changes."""

from benchmark import evaluate_tickets


def compare(common_count: int) -> dict:
    return evaluate_tickets(int(common_count))


if __name__ == "__main__":
    import gradio as gr

    gr.Interface(
        fn=compare,
        inputs=gr.Slider(1, 20, value=9, step=1, label="Common tickets per rare ticket"),
        outputs=gr.JSON(label="Accuracy, macro F1, and category results"),
        title="Can Accuracy Hide Rare Ticket Mistakes?",
        description="Add common tickets and see what happens when the baseline misses the rare category.",
    ).launch()
