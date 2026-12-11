from demo import Asset, answer

def test_visual_and_text_evidence_are_ranked():
    items = [Asset("a", "steel fracture", ("crack",)), Asset("b", "sales", ("chart",))]
    assert answer("steel crack", items)["citations"][0] == "a"


def test_no_match_returns_no_citations():
    items = [Asset("a", "garden", ("leaf",))]
    for query in ("telescope", "", "!"):
        result = answer(query, items)
        assert result["citations"] == []
        assert result["scores"] == []


def test_visual_only_match_excludes_unrelated_assets():
    items = [
        Asset("chart", "sales", ("bar chart",)),
        Asset("plant", "specimen", ("GREEN Leaf",)),
    ]
    assert answer("leaf", items)["citations"] == ["plant"]
    assert answer("sales", items)["citations"] == ["chart"]
