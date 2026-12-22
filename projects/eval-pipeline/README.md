# EvalGate

**Continuous LLM evaluation** reference implementation with a deterministic execution harness and a fail-closed release gate.

## Why this improvement matters

An average can hide one badly performing example. EvalGate now checks both:

1. the candidate's mean score against the baseline; and
2. the number of candidate examples below a configurable regression threshold.

By default, any score below `0.8` blocks release even when the candidate average improved. The returned `regression_indexes` and `reasons` make the decision auditable.

## Working demo

```bash
python demo.py
python -m unittest -v test_demo.py
```

```python
from demo import run_pipeline

result = run_pipeline(
    [0.97, 0.97, 0.98, 0.65],
    regression_threshold=0.8,
    max_regressions=0,
)
assert result["release_gate"] == "blocked"
```

## API contract

`run_pipeline(candidate_scores, *, baseline_scores=None, allowed_mean_drop=0.01, regression_threshold=0.8, max_regressions=0) -> dict`

Scores must be finite numbers from 0 to 1. Empty score lists and invalid gate settings are rejected instead of producing misleading results.

## Platform-ready examples

- [Kaggle notebook](kaggle/evalgate_tail_regression.ipynb): standalone comparison of mean-only and tail-aware release decisions.
- [Hugging Face Space](hf_space/): Gradio interface for testing thresholds and regression budgets.

These files are reusable drafts until published to an owned Kaggle notebook and Hugging Face Space.

## Production hardening

Persist per-example IDs with every score, version the golden dataset, segment regressions by critical slice, add confidence intervals, and require explicit approval for any non-zero regression budget.
