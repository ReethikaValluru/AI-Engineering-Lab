"""Compare two classifiers on the same labelled examples."""

from collections.abc import Mapping


def compare(expected: Mapping[str, str], before: Mapping[str, str],
            after: Mapping[str, str]) -> dict[str, list[str]]:
    """Return sorted example IDs grouped by the change in correctness."""
    if not expected:
        raise ValueError("Provide at least one labelled example.")
    if expected.keys() != before.keys() or expected.keys() != after.keys():
        raise ValueError("Both classifiers must predict exactly the labelled examples.")

    outcomes = {key: [] for key in ("both_correct", "improved", "regressed", "both_wrong")}
    by_correctness = {
        (True, True): "both_correct",
        (False, True): "improved",
        (True, False): "regressed",
        (False, False): "both_wrong",
    }
    for example in sorted(expected):
        was_correct = before[example] == expected[example]
        is_correct = after[example] == expected[example]
        outcomes[by_correctness[was_correct, is_correct]].append(example)
    return outcomes


EXPECTED = {"sign-1": "exit", "sign-2": "quiet", "sign-3": "open", "sign-4": "closed"}
BEFORE = {"sign-1": "exit", "sign-2": "open", "sign-3": "open", "sign-4": "open"}
AFTER = {"sign-1": "exit", "sign-2": "quiet", "sign-3": "closed", "sign-4": "open"}


if __name__ == "__main__":
    for change, examples in compare(EXPECTED, BEFORE, AFTER).items():
        print(change, len(examples), examples)
