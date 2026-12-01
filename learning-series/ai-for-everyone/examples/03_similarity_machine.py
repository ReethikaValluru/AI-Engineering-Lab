"""Lesson 03: recommend an activity using interpretable similarity."""

ACTIVITIES = {
    "drawing": {"quiet": 1.0, "indoors": 1.0, "movement": 0.1},
    "football": {"quiet": 0.0, "indoors": 0.0, "movement": 1.0},
    "board_game": {"quiet": 0.6, "indoors": 1.0, "movement": 0.2},
}


def similarity(wanted: dict[str, float], candidate: dict[str, float]) -> float:
    difference = sum(abs(wanted[key] - candidate[key]) for key in wanted)
    return 1.0 - difference / len(wanted)


def recommend(quiet: float, indoors: float, movement: float) -> list[tuple[str, float]]:
    wanted = {"quiet": quiet, "indoors": indoors, "movement": movement}
    ranked = [(name, round(similarity(wanted, features), 2)) for name, features in ACTIVITIES.items()]
    return sorted(ranked, key=lambda item: item[1], reverse=True)


if __name__ == "__main__":
    print(recommend(quiet=0.8, indoors=1.0, movement=0.2))
