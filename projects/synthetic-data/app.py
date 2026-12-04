"""Gradio demo for comparing seeded synthetic batches."""

from demo import run_pipeline


def compare_batches(first_seed: int, second_seed: int) -> dict:
    first = run_pipeline(rows=5, seed=first_seed)
    second = run_pipeline(rows=5, seed=second_seed)
    return {"same_records": first["records"] == second["records"], "first": first, "second": second}


def build_app():
    import gradio as gr

    return gr.Interface(
        fn=compare_batches,
        inputs=[gr.Number(value=7, precision=0, label="First seed"),
                gr.Number(value=19, precision=0, label="Second seed")],
        outputs=gr.JSON(label="Synthetic batches"),
        title="SynthFactory seed comparison",
        examples=[[7, 7], [7, 19]],
    )


if __name__ == "__main__":
    build_app().launch()
