"""Gradio demo for comparing synthetic approval proposals."""

from demo import run_pipeline


def compare_proposals(first: str, second: str) -> dict:
    proposals = [run_pipeline(goal) for goal in (first, second)]
    return {
        "same_checkpoint": proposals[0]["checkpoint"] == proposals[1]["checkpoint"],
        "proposals": proposals,
    }


if __name__ == "__main__":
    import gradio as gr

    gr.Interface(
        fn=compare_proposals,
        inputs=[
            gr.Textbox(label="First synthetic goal"),
            gr.Textbox(label="Second synthetic goal"),
        ],
        outputs=gr.JSON(label="Proposal checkpoints"),
        examples=[
            ["Prepare refund for order 481", "Prepare refund for order 481"],
            ["Prepare refund for order 481", "Prepare refund for order 482"],
        ],
        title="ApproveAgent checkpoint comparison",
    ).launch()
