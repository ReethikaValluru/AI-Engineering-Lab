"""Optional Gradio Space for synthetic Python snippets; never executes input."""
from demo import review

def inspect_source(source: str) -> list[dict]:
    return review(source)

if __name__ == "__main__":
    import gradio as gr
    gr.Interface(fn=inspect_source, inputs=gr.Textbox(lines=8, label="Python snippet"),
                 outputs=gr.JSON(label="Findings"),
                 title="ReviewPilot: syntax-aware review",
                 description="Static AST checks only. No code execution. Use synthetic snippets; do not submit secrets.",
                 examples=[["x = 1"], ["if True:"]]).launch()
