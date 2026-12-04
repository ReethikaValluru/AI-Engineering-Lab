"""SynthFactory: deterministic executable reference pipeline."""

from __future__ import annotations

def run_pipeline(rows: int = 5, seed: int = 7) -> dict:
    import random
    generator = random.Random(seed)
    severities = ["low", "medium", "high"]
    records = [{"ticket_id": f"SYN-{i:04d}", "severity": severities[i % 3], "latency_ms": generator.randint(80, 900)} for i in range(rows)]
    return {"records": records, "rows": rows, "schema_validity": 1.0, "pii_leaks": 0, "lineage": {"seed": seed, "generator": "deterministic-v1"}}

if __name__ == "__main__":
    import json
    print(json.dumps(run_pipeline(), indent=2))
