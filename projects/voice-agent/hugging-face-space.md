# Hugging Face Space deployment

The files in `space/` form a small Gradio Space that demonstrates VoxAgent's deterministic silence gate. The interface accepts typed text only; it does not collect or upload microphone recordings.

## Publish to an owned Space

1. Create a Gradio Space in your Hugging Face account.
2. Copy `space/app.py` and `space/requirements.txt` to the Space root.
3. Copy `demo.py` to the Space root and change `PROJECT_DIR` in `app.py` to `Path(__file__).resolve().parent`, or preserve this repository's directory structure.
4. Use the title `VoxAgent Silence Gate` and the Apache-2.0 license if the repository license is retained.
5. Verify the blank, weather, and general-response examples before making the Space public.

Expected blank-input behavior: `status` is `silence`, only `vad_ms` is non-zero, and `speech_detected` is `false`.
