"""Explore two next-word strategies using fictional packing lists."""

from tiny_text_generator import generate, learn_pairs

MODEL = learn_pairs(["we pack hats", "we pack books", "we pack books"])


def compare(seed: int) -> tuple[str, str]:
    return generate(MODEL, seed=int(seed)), generate(MODEL, strategy="greedy")


if __name__ == "__main__":
    import gradio as gr

    gr.Interface(
        fn=compare,
        inputs=gr.Slider(0, 20, step=1, value=0, label="Seed for the word draw"),
        outputs=[gr.Textbox(label="Weighted draw"), gr.Textbox(label="Most frequent choice")],
        title="Pick the Next Word",
        description="The practice phrases mention hats once and books twice. Change the seed to compare draws.",
    ).launch()
