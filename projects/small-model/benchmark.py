"""Score NarrowTune ticket categories on a labelled evaluation set."""

from collections import Counter
from collections.abc import Sequence

from demo import run_pipeline

COMMON_LABEL = "firmware_upgrade"
RARE_LABEL = "network_fault"


def score_predictions(expected: Sequence[str], predicted: Sequence[str]) -> dict:
    """Return accuracy and equally weighted F1 across observed labels."""
    if not expected or len(expected) != len(predicted):
        raise ValueError("Supply equally sized, nonempty expected and predicted labels.")
    support = Counter(expected)
    guesses = Counter(predicted)
    correct = Counter(label for label, guess in zip(expected, predicted) if label == guess)
    by_label = {
        label: {"support": support[label], "f1": 2 * correct[label] / (support[label] + guesses[label])}
        for label in sorted(support.keys() | guesses.keys())
    }
    return {
        "accuracy": sum(correct.values()) / len(expected),
        "macro_f1": sum(row["f1"] for row in by_label.values()) / len(by_label),
        "by_label": by_label,
    }


def evaluate_tickets(common_count: int = 9) -> dict:
    """Compare NarrowTune with a majority baseline on fictional tickets."""
    tickets = [("bios upgrade", COMMON_LABEL)] * common_count + [("ethernet packet", RARE_LABEL)]
    expected = [label for _, label in tickets]
    return {
        "majority_baseline": score_predictions(expected, [COMMON_LABEL] * len(tickets)),
        "narrowtune": score_predictions(expected, [run_pipeline(text)["label"] for text, _ in tickets]),
    }


if __name__ == "__main__":
    import json

    print(json.dumps(evaluate_tickets(), indent=2))
