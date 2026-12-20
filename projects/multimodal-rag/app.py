"""Gradio demo using a synthetic text and visual-label collection."""

from demo import Asset, answer

ASSETS = [
    Asset("chart", "Monthly sales", ("bar chart",)),
    Asset("plant", "Garden specimen", ("Green Leaf",)),
]


def search(query: str) -> dict:
    return answer(query, ASSETS)


if __name__ == "__main__":
    import gradio as gr

    gr.Interface(
        fn=search,
        inputs=gr.Textbox(label="Search query"),
        outputs=gr.JSON(label="Matching evidence"),
        examples=[["leaf"], ["sales"], ["telescope"]],
        title="VisionRAG evidence explorer",
    ).launch()
