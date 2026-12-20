"""ApproveAgent: deterministic executable reference pipeline."""

from __future__ import annotations

import hashlib
import json


def run_pipeline(goal: str) -> dict:
    risky = any(term in goal.lower() for term in ("refund", "delete", "transfer", "publish"))
    state = "awaiting_approval" if risky else "ready_to_execute"
    tool = "issue_refund" if "refund" in goal.lower() else "generic_action"
    proposal = json.dumps([goal, state, tool], ensure_ascii=True, separators=(",", ":"))
    checkpoint = "cp_" + hashlib.sha256(proposal.encode("utf-8")).hexdigest()
    return {"goal": goal, "state": state, "risk": "high" if risky else "low", "proposed_tool": tool, "checkpoint": checkpoint, "side_effect_executed": False}

if __name__ == "__main__":
    import json
    print(json.dumps(run_pipeline("Prepare refund for order 481"), indent=2))
