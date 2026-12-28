"""Find a short connection between two GraphWeaver entities."""

from collections import deque
from collections.abc import Mapping


def shortest_path(
    edges: Mapping[str, set[str]], start: str, target: str, max_hops: int = 2
) -> list[str] | None:
    """Return a shortest entity path within the hop limit, if one exists."""
    if max_hops < 0:
        raise ValueError("max_hops must be non-negative")
    if start not in edges or target not in edges:
        return None

    parents: dict[str, str | None] = {start: None}
    pending = deque([(start, 0)])
    while pending:
        node, hops = pending.popleft()
        if node == target:
            path = [node]
            parent = parents[node]
            while parent is not None:
                path.append(parent)
                parent = parents[parent]
            return path[::-1]
        if hops == max_hops:
            continue
        for neighbor in sorted(edges.get(node, ())):
            if neighbor not in parents:
                parents[neighbor] = node
                pending.append((neighbor, hops + 1))
    return None


if __name__ == "__main__":
    from demo import KnowledgeGraph

    graph = KnowledgeGraph()
    graph.add_fact("Bee", "visits", "Flower")
    graph.add_fact("Flower", "produces", "Seed")
    print(shortest_path(graph.edges, "Bee", "Seed"))
