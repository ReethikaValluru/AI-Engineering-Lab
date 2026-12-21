"""RouteLLM: deterministic executable reference pipeline."""

from __future__ import annotations

def run_pipeline(task: str, max_latency_ms: int = 800) -> dict:
    models = [
        {"name": "local-8b", "capabilities": {"chat", "extract"}, "latency": 420, "cost": 0.0004},
        {"name": "cloud-large", "capabilities": {"chat", "extract", "reason"}, "latency": 760, "cost": 0.0048},
    ]
    eligible = [m for m in models if task in m["capabilities"] and m["latency"] <= max_latency_ms]
    ranked = sorted(eligible, key=lambda model: (model["cost"], model["latency"]))
    primary = ranked[0] if ranked else None
    return {
        "route": primary["name"] if primary else None,
        "latency_budget_ms": max_latency_ms,
        "estimated_cost_usd": primary["cost"] if primary else None,
        "fallback": ranked[1]["name"] if len(ranked) > 1 else None,
    }


if __name__ == "__main__":
    import json

    print(json.dumps(run_pipeline("chat", 500), indent=2))
