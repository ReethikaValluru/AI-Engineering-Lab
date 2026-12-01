"""Lesson 01: compare explicit rules with pattern learning."""

def rule_robot(temperature_c: float) -> str:
    return "wear a jacket" if temperature_c < 18 else "a jacket is optional"


def learned_threshold(examples: list[tuple[float, str]]) -> float:
    cold = [value for value, label in examples if label == "jacket"]
    warm = [value for value, label in examples if label == "no_jacket"]
    if not cold or not warm:
        raise ValueError("Training data needs both labels")
    return (max(cold) + min(warm)) / 2


def learning_robot(temperature_c: float, examples: list[tuple[float, str]]) -> str:
    threshold = learned_threshold(examples)
    return "wear a jacket" if temperature_c < threshold else "a jacket is optional"


if __name__ == "__main__":
    training_examples = [(8, "jacket"), (12, "jacket"), (17, "jacket"), (21, "no_jacket"), (27, "no_jacket")]
    for temperature in (10, 19, 25):
        print(temperature, rule_robot(temperature), learning_robot(temperature, training_examples))
