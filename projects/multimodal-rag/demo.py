"""VisionRAG: deterministic multimodal retrieval demo with reciprocal-rank fusion."""
from dataclasses import dataclass
import re

@dataclass(frozen=True)
class Asset:
    asset_id: str
    text: str
    visual_labels: tuple[str, ...]

def tokens(value: str) -> set[str]:
    return set(re.findall(r"[a-z0-9]+", value.lower()))

def rank(query: str, assets: list[Asset], k: int = 60) -> list[tuple[Asset, float]]:
    q = tokens(query)
    text_matches = [(asset, len(q & tokens(asset.text))) for asset in assets]
    visual_matches = [
        (asset, len(q & tokens(" ".join(asset.visual_labels)))) for asset in assets
    ]
    fused = {}
    for matches in (text_matches, visual_matches):
        matching = [(asset, count) for asset, count in matches if count > 0]
        ordered = sorted(matching, key=lambda item: (-item[1], item[0].asset_id))
        for position, (asset, _) in enumerate(ordered, 1):
            fused[asset] = fused.get(asset, 0.0) + 1 / (k + position)
    return sorted(fused.items(), key=lambda item: (-item[1], item[0].asset_id))


def answer(query: str, assets: list[Asset]) -> dict:
    hits = rank(query, assets)[:2]
    message = "Matching evidence found." if hits else "No matching evidence found."
    return {
        "answer": message,
        "citations": [asset.asset_id for asset, _ in hits],
        "scores": [round(score, 4) for _, score in hits],
    }


if __name__ == "__main__":
    corpus = [Asset("fig-01", "Crack propagation after cyclic loading", ("microscope", "crack", "steel")),
              Asset("table-02", "Model latency and retrieval precision", ("chart", "latency", "precision"))]
    print(answer("steel crack microscope", corpus))
