"""Interactive DriftWatch demo for Hugging Face Spaces."""

from demo import report_csv


def evaluate(reference: str, current: str) -> dict:
    try:
        return report_csv(reference, current)
    except ValueError as error:
        return {"error": str(error)}


if __name__ == "__main__":
    import gradio as gr

    app = gr.Interface(
        fn=evaluate,
        inputs=[
            gr.Textbox(label="Reference window", value=",".join(map(str, range(20)))),
            gr.Textbox(label="Current window", value=",".join(map(str, range(20)))),
        ],
        outputs=gr.JSON(label="Drift report"),
        examples=[
            [",".join(map(str, range(20))), ",".join(map(str, range(20)))],
            [",".join(map(str, range(20))), ",".join(map(str, range(100, 120)))],
            ["0,1,2,3,4", "10,11,12,13,14"],
        ],
        title="DriftWatch",
        description=(
            "Compare two comma-separated feature windows with PSI. Windows with fewer "
            "than 20 observations are marked insufficient instead of recommending retraining."
        ),
    )
    app.launch()
