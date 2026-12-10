from demo import KnowledgeGraph, grounded_context

def test_two_hop_context():
    g = KnowledgeGraph(); g.add_fact("A", "links", "B"); g.add_fact("B", "links", "C")
    assert len(grounded_context(g, "A")["facts"]) == 2


def test_depth_zero_includes_incoming_and_outgoing_facts():
    graph = KnowledgeGraph()
    graph.add_fact("Chess club", "meets in", "Room 8")
    graph.add_fact("Room 8", "is on", "First floor")
    graph.add_fact("First floor", "belongs to", "Main building")
    assert graph.neighborhood("Room 8", depth=0) == [
        "Chess club meets in Room 8",
        "Room 8 is on First floor",
    ]


def test_fact_seen_at_both_endpoints_appears_only_once():
    graph = KnowledgeGraph()
    graph.add_fact("Chess club", "meets in", "Room 8")
    assert graph.neighborhood("Room 8", depth=1) == ["Chess club meets in Room 8"]
