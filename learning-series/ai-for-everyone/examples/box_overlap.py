"""Compare two labelled picture boxes by intersection over union."""

from math import isfinite


def overlap(first: tuple[float, float, float, float],
            second: tuple[float, float, float, float]) -> float:
    """Use (left, top, right, bottom) coordinates with positive area."""
    areas = []
    for box in (first, second):
        left, top, right, bottom = box
        if not all(isfinite(value) and 0 <= value <= 100 for value in box):
            raise ValueError("Coordinates must be finite and between 0 and 100.")
        if right <= left or bottom <= top:
            raise ValueError("Each box must have positive width and height.")
        areas.append((right - left) * (bottom - top))

    width = max(0, min(first[2], second[2]) - max(first[0], second[0]))
    height = max(0, min(first[3], second[3]) - max(first[1], second[1]))
    shared = width * height
    return shared / (sum(areas) - shared)


REFERENCE = (0, 0, 4, 4)

if __name__ == "__main__":
    print("Identical:", overlap(REFERENCE, REFERENCE))
    print("Half shifted:", overlap(REFERENCE, (2, 0, 6, 4)))
    print("Touching:", overlap(REFERENCE, (4, 0, 8, 4)))
