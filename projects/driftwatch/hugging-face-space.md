---
title: DriftWatch
sdk: gradio
app_file: app.py
---

# DriftWatch

Compare two feature windows using the population stability index (PSI). The app displays PSI, drift status, and a retraining flag. Use the sample inputs to see stable, drifted, and insufficient-data results.

For deployment, copy this file to the Space as `README.md` and place `app.py` and `demo.py` alongside it. The examples use synthetic data and run without a model checkpoint.

The PSI thresholds and 20-observation minimum are illustrative. Validate both against historical volume and false-alert rates before using the retraining flag in production.
