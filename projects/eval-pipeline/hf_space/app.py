"""Gradio Space for exploring EvalGate's tail-regression gate."""

from __future__ import annotations

import math


def evaluate_scores(
    scores_text: str,
    regression_threshold: float = 0.8,
    max_regressions: int = 0,
) -> dict:
    try:
        scores = [float(value.strip()) for value in scores_text.split(",") if value.strip()]
    except ValueError as error:
        return {"error": f"Scores must be comma-separated numbers: {error}"}
    if not scores:
        return {"error": "Enter at least one score."}
    if any(not math.isfinite(score) or not 0 <= score <= 1 for score in scores):
        return {"error": "Every score must be a finite number from 0 to 1."}

    baseline = [0.86, 0.89, 0.91, 0.88]
    candidate = sum(scores) / len(scores)
    baseline_mean = sum(baseline) / len(baseline)
    indexes = [index for index, score in enumerate(scores) if score < regression_threshold]
    reasons = []
    if candidate - baseline_mean < -0.01:
        reasons.append("mean_score_regressed")
    if len(indexes) > int(max_regressions):
        reasons.append("regression_budget_exceeded")
    return {
        "candidate_mean": round(candidate, 4),
        "baseline_mean": round(baseline_mean, 4),
        "release_gate": "blocked" if reasons else "pass",
        "regression_indexes": indexes,
        "reasons": reasons,
    }


def build_demo():
    import gradio as gr

    with gr.Blocks(title="EvalGate Tail Regression Explorer") as demo:
        gr.Markdown("# EvalGate\nSee why a healthy average can still hide one bad result.")
        scores = gr.Textbox(value="0.97, 0.97, 0.98, 0.65", label="Candidate scores")
        threshold = gr.Slider(0, 1, value=0.8, step=0.01, label="Regression threshold")
        budget = gr.Slider(0, 5, value=0, step=1, label="Allowed regressions")
        output = gr.JSON(label="Gate decision")
        gr.Button("Evaluate").click(evaluate_scores, [scores, threshold, budget], output)
    return demo


if __name__ == "__main__":
    build_demo().launch()
