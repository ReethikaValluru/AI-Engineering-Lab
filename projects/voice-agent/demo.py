"""VoxAgent: deterministic executable reference pipeline."""

from __future__ import annotations

import re


def run_pipeline(transcript: str) -> dict:
    stages = {"vad_ms": 32, "asr_ms": 181, "llm_ttft_ms": 238, "tts_ttfa_ms": 169}
    total = sum(stages.values())
    intent = "weather_lookup" if re.search(r"\bweather\b", transcript, re.IGNORECASE) else "general_response"
    return {"transcript": transcript, "intent": intent, **stages, "total_ms": total, "barge_in": True, "sla_met": total < 1000}

if __name__ == "__main__":
    import json
    print(json.dumps(run_pipeline("What is the weather in Hannover?"), indent=2))
