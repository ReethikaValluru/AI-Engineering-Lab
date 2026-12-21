# DriftWatch

A model-monitoring reference that calculates population stability index (PSI), assigns operational severity, and produces a machine-readable retraining recommendation. By default, each window needs at least 20 observations before DriftWatch can recommend retraining; smaller windows return `insufficient_data` with their sample sizes.

## Run

```bash
python demo.py
python -m pytest -q
```

The 20-observation default is a demonstration safeguard, not a universal statistical rule. Choose a minimum from historical volume and false-alert testing before production use.

Production extensions: windowed metrics, concept-drift tests, label-delay handling, alert deduplication, dashboards, and automated retraining gates.

## Kaggle and Hugging Face

Import `kaggle_drift_demo.ipynb` into Kaggle and run all cells to check stable, drifted, insufficient, and invalid inputs. The notebook uses synthetic data and requires no downloads. For Hugging Face Spaces, see [the Space README](hugging-face-space.md).
