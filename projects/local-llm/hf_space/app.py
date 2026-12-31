"""Compare dispatch strategies using two fictional queues."""

from scheduler import round_robin


def compare(count_a: int, count_b: int) -> tuple[str, str]:
    queues = {
        "A": [f"A{i}" for i in range(1, int(count_a) + 1)],
        "B": [f"B{i}" for i in range(1, int(count_b) + 1)],
    }
    grouped = [request for requests in queues.values() for request in requests]
    alternating = [request for _, request in round_robin(queues)]
    return ", ".join(grouped) or "No requests", ", ".join(alternating) or "No requests"


if __name__ == "__main__":
    import gradio as gr

    gr.Interface(
        fn=compare,
        inputs=[
            gr.Slider(0, 8, value=5, step=1, label="Class A requests"),
            gr.Slider(0, 8, value=1, step=1, label="Class B requests"),
        ],
        outputs=[gr.Textbox(label="Class A first"), gr.Textbox(label="Round robin")],
        title="Take Turns with AI Requests",
        description="Change the lengths of the two queues and compare when Class B gets its first turn.",
    ).launch()
