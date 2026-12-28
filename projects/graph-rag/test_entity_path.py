import unittest

from demo import KnowledgeGraph
from entity_path import shortest_path


class EntityPathTest(unittest.TestCase):
    def setUp(self):
        graph = KnowledgeGraph()
        for left, right in [("A", "C"), ("C", "D"), ("A", "B"), ("B", "D"),
                            ("A", "E"), ("E", "F"), ("F", "D"), ("X", "Y")]:
            graph.add_fact(left, "links", right)
        self.edges = graph.edges

    def test_shortest_path_uses_stable_order_for_ties(self):
        self.assertEqual(shortest_path(self.edges, "A", "D", 3), ["A", "B", "D"])

    def test_hop_limit_and_disconnected_graph(self):
        self.assertIsNone(shortest_path(self.edges, "A", "D", 1))
        self.assertIsNone(shortest_path(self.edges, "A", "X", 9))

    def test_zero_hops(self):
        self.assertEqual(shortest_path(self.edges, "A", "A", 0), ["A"])
        self.assertIsNone(shortest_path(self.edges, "A", "B", 0))

    def test_unknown_entity_does_not_modify_graph(self):
        self.assertIsNone(shortest_path(self.edges, "missing", "A"))
        self.assertNotIn("missing", self.edges)

    def test_negative_hop_limit_is_rejected(self):
        with self.assertRaises(ValueError):
            shortest_path(self.edges, "A", "B", -1)
