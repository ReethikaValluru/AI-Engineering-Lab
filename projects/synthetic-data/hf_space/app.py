"""Explore severity coverage using generated tickets."""

from demo import run_pipeline
from severity_audit import audit_severity


def preview(rows: int) -> dict:
    return audit_severity(run_pipeline(rows=int(rows))["records"])


if __name__ == "__main__":
    import gradio as gr

    gr.Interface(
        fn=preview,
        inputs=gr.Slider(0, 30, step=1, value=2, label="Synthetic tickets"),
        outputs=gr.JSON(label="Severity coverage"),
        title="SynthFactory Severity Coverage",
        description="Try 2 and 6 tickets. Which categories appear in each batch?",
    ).launch()
