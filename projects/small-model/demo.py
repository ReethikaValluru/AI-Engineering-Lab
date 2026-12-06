"""NarrowTune: deterministic executable reference pipeline."""

from __future__ import annotations

import re


def run_pipeline(text: str) -> dict:
    labels = {"storage_controller_failure": {"raid", "controller", "disk"}, "firmware_upgrade": {"firmware", "upgrade", "bios"}, "network_fault": {"network", "ethernet", "packet"}}
    words = set(re.findall(r"\b\w+\b", text.casefold()))
    scored = {label: len(words & keys) for label, keys in labels.items()}
    best_score = max(scored.values())
    candidates = [label for label, score in scored.items() if score == best_score and score]
    label = candidates[0] if len(candidates) == 1 else "needs_review"
    confidence = round(0.5 + best_score * 0.15, 2) if label != "needs_review" else 0.0
    return {
        "label": label,
        "confidence": confidence,
        "adapter": "domain-qlora-v1",
        "quantization": "4-bit",
        "candidate_labels": candidates,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(run_pipeline("RAID controller disk failure"), indent=2))
