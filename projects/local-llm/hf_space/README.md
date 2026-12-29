---
title: LocalServe Batch Capacity
sdk: gradio
app_file: app.py
---

# LocalServe Batch Capacity

Try 8 GB and 12 GB. At 8 GB, two synthetic prompts enter the simulated batch
and one waits. At 12 GB, all three enter the batch. Compare the active token
count and cache estimate. The numbers are simulation outputs.

To publish to an owned Gradio Space, put this README, this directory's
`app.py`, and the parent directory's `demo.py` in the Space repository root.
