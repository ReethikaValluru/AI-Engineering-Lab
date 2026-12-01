"""Lesson 04: a tiny next-word generator, not a language model."""
from collections import defaultdict
import random


def learn_pairs(sentences: list[str]) -> dict[str, list[str]]:
    choices: dict[str, list[str]] = defaultdict(list)
    for sentence in sentences:
        words = ["<START>", *sentence.lower().split(), "<END>"]
        for current, following in zip(words, words[1:]):
            choices[current].append(following)
    return dict(choices)


def generate(model: dict[str, list[str]], seed: int = 7, limit: int = 20) -> str:
    random.seed(seed)
    current = "<START>"
    output = []
    for _ in range(limit):
        following = random.choice(model.get(current, ["<END>"]))
        if following == "<END>":
            break
        output.append(following)
        current = following
    return " ".join(output)


if __name__ == "__main__":
    corpus = ["robots learn from examples", "robots help people", "people check ai answers"]
    print(generate(learn_pairs(corpus)))
