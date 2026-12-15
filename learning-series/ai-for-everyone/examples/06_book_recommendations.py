"""A small, transparent book recommender using invented titles and tags."""

BOOKS = {
    "Moon Mystery": {"space", "mystery"},
    "Rocket Riddle": {"space", "mystery"},
    "Star Map": {"space", "adventure"},
    "Garden Quest": {"nature", "adventure"},
    "Piano Practice": {"music"},
}
GENRES = {
    "Moon Mystery": "mystery",
    "Rocket Riddle": "mystery",
    "Star Map": "adventure",
    "Garden Quest": "adventure",
    "Piano Practice": "music",
}


def recommend(interests: set[str], seen: set[str] | None = None,
              limit: int = 3, diverse: bool = False) -> list[dict]:
    """Rank positive tag matches; optionally promote different genres."""
    if limit < 0:
        raise ValueError("limit cannot be negative")
    seen = seen or set()
    candidates = []
    for title, tags in BOOKS.items():
        matches = interests & tags
        if title not in seen and matches:
            candidates.append({"title": title, "genre": GENRES[title],
                               "score": len(matches), "matched_tags": sorted(matches)})
    candidates.sort(key=lambda item: (-item["score"], item["title"]))
    if diverse:
        first, rest, genres = [], [], set()
        for item in candidates:
            if item["genre"] in genres:
                rest.append(item)
            else:
                first.append(item)
                genres.add(item["genre"])
        candidates = first + rest
    return candidates[:limit]


if __name__ == "__main__":
    interests = {"space", "mystery"}
    print("Relevance only:", recommend(interests, limit=2))
    print("More variety:", recommend(interests, limit=2, diverse=True))
