"""Summarise severity coverage in a SynthFactory batch."""

SEVERITIES = ("low", "medium", "high")


def audit_severity(records: list[dict]) -> dict:
    """Count known labels and flag missing or unexpected labels."""
    counts = dict.fromkeys(SEVERITIES, 0)
    invalid_rows = 0
    for record in records:
        label = record.get("severity")
        if isinstance(label, str) and label in counts:
            counts[label] += 1
        else:
            invalid_rows += 1

    return {
        "total_rows": len(records),
        "severity_counts": counts,
        "missing_severities": [label for label, count in counts.items() if count == 0],
        "invalid_rows": invalid_rows,
    }


if __name__ == "__main__":
    import json

    from demo import run_pipeline

    print(json.dumps(audit_severity(run_pipeline(rows=2)["records"]), indent=2))
