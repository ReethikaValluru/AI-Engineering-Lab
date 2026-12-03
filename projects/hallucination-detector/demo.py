"""ClaimGuard: deterministic executable reference pipeline."""

from __future__ import annotations

import re

SENTENCE_BOUNDARY = re.compile(r"[!?]+|(?<![0-9])\.|\.(?![0-9])")
NUMBER = re.compile(r"(?<!\w)[+-]?[0-9]+(?:[.,][0-9]+)*(?:%|\b)")


def run_pipeline(answer: str, evidence: str) -> dict:
    claims = [c.strip() for c in SENTENCE_BOUNDARY.split(answer) if c.strip()]
    evidence_words = set(evidence.lower().split())
    evidence_numbers = set(NUMBER.findall(evidence))
    rows = []
    for claim in claims:
        words = set(claim.lower().split())
        support = len(words & evidence_words) / max(1, len(words))
        missing_numbers = sorted(set(NUMBER.findall(claim)) - evidence_numbers)
        rows.append({"claim": claim, "support": round(support, 3), "supported": support >= 0.45 and not missing_numbers, "missing_numbers": missing_numbers})
    ratio = sum(r["supported"] for r in rows) / max(1, len(rows))
    return {"claims": rows, "supported_ratio": round(ratio, 3), "decision": "allow" if ratio == 1 else "verify"}

if __name__ == "__main__":
    import json
    print(json.dumps(run_pipeline(
        "The warranty lasts 2.5 years.",
        "The warranty lasts 1.5 years.",
    ), indent=2))
