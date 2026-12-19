from pathlib import Path
from runpy import run_path

lab = run_path(str(Path(__file__).parents[1] / "examples" / "box_overlap.py"))


def explore(shift):
    shifted = (shift, 0, shift + 4, 4)
    return round(lab["overlap"](lab["REFERENCE"], shifted), 4)


if __name__ == "__main__":
    import gradio as gr

    gr.Interface(
        fn=explore,
        inputs=gr.Slider(0, 8, step=1, value=2, label="Move the second box right"),
        outputs=gr.Number(label="Intersection over union"),
        title="Do these two boxes agree?",
        description="Slide one four-square-wide box right and see how the overlap score changes.",
    ).launch()
