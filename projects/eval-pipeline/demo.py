"""EvalGate: deterministic executable reference pipeline."""

from __future__ import annotations

import math

BASELINE_SCORES = [0.86, 0.89, 0.91, 0.88]


def _validate_scores(name: str, scores: list[float]) -> None:
    if not scores:
        raise ValueError(f"{name} must contain at least one score")
    for index, score in enumerate(scores):
        if isinstance(score, bool) or not isinstance(score, (int, float)):
            raise TypeError(f"{name}[{index}] must be a number")
        if not math.isfinite(score) or not 0 <= score <= 1:
            raise ValueError(f"{name}[{index}] must be between 0 and 1")


def run_pipeline(
    candidate_scores: list[float],
    *,
    baseline_scores: list[float] | None = None,
    allowed_mean_drop: float = 0.01,
    regression_threshold: float = 0.8,
    max_regressions: int = 0,
) -> dict:
    """Compare candidate scores with a baseline and apply a fail-closed gate.

    The mean delta protects overall quality. The regression budget separately
    prevents a good average from hiding badly performing examples.
    """
    baseline = BASELINE_SCORES if baseline_scores is None else baseline_scores
    _validate_scores("candidate_scores", candidate_scores)
    _validate_scores("baseline_scores", baseline)
    if not 0 <= allowed_mean_drop <= 1:
        raise ValueError("allowed_mean_drop must be between 0 and 1")
    if not 0 <= regression_threshold <= 1:
        raise ValueError("regression_threshold must be between 0 and 1")
    if isinstance(max_regressions, bool) or not isinstance(max_regressions, int) or max_regressions < 0:
        raise ValueError("max_regressions must be a non-negative integer")

    candidate_mean = sum(candidate_scores) / len(candidate_scores)
    baseline_mean = sum(baseline) / len(baseline)
    delta = candidate_mean - baseline_mean
    regression_indexes = [
        index for index, score in enumerate(candidate_scores) if score < regression_threshold
    ]

    reasons = []
    if delta < -allowed_mean_drop:
        reasons.append("mean_score_regressed")
    if len(regression_indexes) > max_regressions:
        reasons.append("regression_budget_exceeded")

    return {
        "candidate": round(candidate_mean, 4),
        "baseline": round(baseline_mean, 4),
        "delta": round(delta, 4),
        "release_gate": "blocked" if reasons else "pass",
        "regressions": len(regression_indexes),
        "regression_indexes": regression_indexes,
        "reasons": reasons,
    }


if __name__ == "__main__":
    import json

    print(json.dumps(run_pipeline([0.97, 0.97, 0.98, 0.65]), indent=2))
