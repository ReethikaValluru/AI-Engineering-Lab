"""Optional Gradio demo for the fictional book catalogue."""
from pathlib import Path
from runpy import run_path

recommend = run_path(str(Path(__file__).parents[1] / "examples" / "06_book_recommendations.py"))["recommend"]


def explore(tags, diverse):
    return recommend(set(tags or []), limit=2, diverse=diverse)


if __name__ == "__main__":
    import gradio as gr
    gr.Interface(
        fn=explore,
        inputs=[gr.CheckboxGroup(["space", "mystery", "adventure", "nature", "music"], value=["space", "mystery"], label="Interests"),
                gr.Checkbox(value=False, label="Prioritise genre variety")],
        outputs=gr.JSON(),
        title="Book recommendations: relevance and variety",
        description="Fictional catalogue and simple tag overlap. No personal data or trained model."
    ).launch()
