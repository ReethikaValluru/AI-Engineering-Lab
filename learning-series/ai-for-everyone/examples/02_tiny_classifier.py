"""Lesson 02: a transparent fruit classifier learned from examples."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Fruit:
    name: str
    roundness: float
    sweetness: float


TRAINING = [
    Fruit("apple", 0.90, 0.65),
    Fruit("apple", 0.82, 0.58),
    Fruit("banana", 0.25, 0.82),
    Fruit("banana", 0.30, 0.75),
]


def distance(a: Fruit, b: Fruit) -> float:
    return ((a.roundness - b.roundness) ** 2 + (a.sweetness - b.sweetness) ** 2) ** 0.5


def predict(roundness: float, sweetness: float) -> dict:
    unknown = Fruit("unknown", roundness, sweetness)
    nearest = min(TRAINING, key=lambda fruit: distance(unknown, fruit))
    score = max(0.0, 1.0 - distance(unknown, nearest))
    return {"prediction": nearest.name, "confidence": round(score, 2), "nearest_example": nearest}


if __name__ == "__main__":
    print(predict(roundness=0.78, sweetness=0.62))
