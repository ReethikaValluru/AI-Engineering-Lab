"""Lesson 04: a tiny next-word generator, not a language model."""
import argparse
from collections import Counter, defaultdict
import random


def learn_pairs(sentences: list[str]) -> dict[str, list[str]]:
    choices: dict[str, list[str]] = defaultdict(list)
    for sentence in sentences:
        words = ["<START>", *sentence.lower().split(), "<END>"]
        for current, following in zip(words, words[1:]):
            choices[current].append(following)
    return dict(choices)


def generate(
    model: dict[str, list[str]],
    seed: int = 7,
    limit: int = 20,
    *,
    strategy: str = "sample",
) -> str:
    """Extend the text by drawing from observations or choosing the most frequent."""
    if strategy not in ("sample", "greedy"):
        raise ValueError("strategy must be 'sample' or 'greedy'")
    rng = random.Random(seed)
    current = "<START>"
    output = []
    for _ in range(limit):
        choices = model.get(current, ["<END>"])
        if strategy == "greedy":
            following = Counter(choices).most_common(1)[0][0]
        else:
            following = rng.choice(choices)
        if following == "<END>":
            break
        output.append(following)
        current = following
    return " ".join(output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compare tiny next-word generation strategies.")
    parser.add_argument("--strategy", choices=("sample", "greedy"), default="sample")
    parser.add_argument("--seed", type=int, default=7)
    args = parser.parse_args()
    corpus = ["robots learn from examples", "robots help people", "people check ai answers"]
    print(generate(learn_pairs(corpus), seed=args.seed, strategy=args.strategy))
