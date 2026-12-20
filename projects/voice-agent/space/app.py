"""Gradio interface for the deterministic VoxAgent voice-activity gate."""

from pathlib import Path
import sys

PROJECT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_DIR))

from demo import run_pipeline  # noqa: E402


def analyze_transcript(transcript: str) -> dict:
    """Return the stage timings and decision for a typed transcript."""

    return run_pipeline(transcript)


if __name__ == "__main__":
    import gradio as gr

    demo = gr.Interface(
        fn=analyze_transcript,
        inputs=gr.Textbox(
            label="Transcript",
            placeholder="Leave blank to simulate silence, or type a spoken request.",
        ),
        outputs=gr.JSON(label="Pipeline result"),
        title="VoxAgent Silence Gate",
        description=(
            "See how voice-activity detection prevents silent input from reaching "
            "ASR, an LLM, or text-to-speech. No microphone data is collected."
        ),
        examples=[[""], ["What is the weather in Hannover?"], ["Tell me a story."]],
    )
    demo.launch()
