"""PromptRegistry: deterministic executable reference pipeline."""

from __future__ import annotations

def run_pipeline(name: str, user_id: str) -> dict:
    import hashlib
    version = "2.4.0"
    rendered = "Respond concisely with verified evidence."
    artifact = f"{name}@{version}:{rendered}"
    digest = hashlib.sha256(artifact.encode()).hexdigest()
    cohort = "B" if int(hashlib.sha256(user_id.encode()).hexdigest(), 16) % 2 else "A"
    return {"name": name, "version": version, "cohort": cohort, "artifact_hash": f"sha256:{digest}", "rendered": rendered}

if __name__ == "__main__":
    import json
    print(json.dumps(run_pipeline("support_reply", "user-42"), indent=2))
