from pathlib import Path
from runpy import run_path

lab = run_path(str(Path(__file__).parents[1] / "examples" / "paired_evaluation.py"))


def explore(quiet_prediction, open_prediction):
    after = {**lab["AFTER"], "sign-2": quiet_prediction, "sign-3": open_prediction}
    outcomes = lab["compare"](lab["EXPECTED"], lab["BEFORE"], after)
    before_correct = len(outcomes["both_correct"]) + len(outcomes["regressed"])
    after_correct = len(outcomes["both_correct"]) + len(outcomes["improved"])
    return {"before_correct": before_correct, "after_correct": after_correct, **outcomes}


if __name__ == "__main__":
    import gradio as gr

    labels = ["exit", "quiet", "open", "closed"]
    gr.Interface(
        fn=explore,
        inputs=[gr.Dropdown(labels, value="quiet", label="New prediction for sign-2 (quiet)"),
                gr.Dropdown(labels, value="closed", label="New prediction for sign-3 (open)")],
        outputs=gr.JSON(),
        title="Compare two classifiers on the same four signs",
    ).launch()
