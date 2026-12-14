# ReviewPilot Space deployment draft

On an owned Gradio Space, copy `demo.py` and `app.py` into its root. Set the Space SDK to Gradio with app_file: app.py. For local use install Gradio and run `python app.py`.

Inputs are synthetic snippets; results are limited static AST findings, not a comprehensive review. Syntax errors suppress deeper checks. No code execution, model inference, credentials or external network calls are required by the callback. Do not submit private source or secrets.
