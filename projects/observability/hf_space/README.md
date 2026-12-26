---
title: TraceLens Stage Breakdown
emoji: 🔎
colorFrom: blue
colorTo: green
sdk: gradio
sdk_version: 5.49.1
app_file: app.py
pinned: false
---

# TraceLens Stage Breakdown

Select a synthetic LLM trace to see latency, tokens, and errors for each stage. The examples require no model, dataset, or credentials.

For an owned Gradio Space, place this README and `app.py` at the Space root alongside the TraceLens [demo.py](../demo.py). That file supplies the shared pipeline. Select each trace after the Space builds to check that the stage marked as slowest matches the example.
