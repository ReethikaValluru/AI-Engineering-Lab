from dataclasses import asdict
from pathlib import Path
from runpy import run_path

predict = run_path(str(Path(__file__).parents[1] / "examples" / "02_tiny_classifier.py"))["predict"]


def explore(roundness, sweetness, threshold):
    result = predict(roundness, sweetness, minimum_similarity=threshold)
    return {**result, "nearest_example": asdict(result["nearest_example"])}


if __name__ == "__main__":
    import gradio as gr

    gr.Interface(
        fn=explore,
        inputs=[gr.Slider(0, 1, value=0.9, step=0.01, label="Roundness"),
                gr.Slider(0, 1, value=0.65, step=0.01, label="Sweetness"),
                gr.Slider(0, 1, value=0.8, step=0.01, label="Minimum similarity")],
        outputs=gr.JSON(),
        title="When should the fruit classifier pass?",
        description="Move the sliders to see when the tiny classifier returns unknown. The confidence field reports a similarity score."
    ).launch()
