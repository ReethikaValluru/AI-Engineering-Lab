"""Explore GraphWeaver paths on a synthetic graph."""

from demo import KnowledgeGraph
from entity_path import shortest_path

GRAPH = KnowledgeGraph()
GRAPH.add_fact("Bee", "visits", "Flower")
GRAPH.add_fact("Flower", "produces", "Seed")
GRAPH.add_fact("Pond", "contains", "Frog")


def show_path(target: str, max_hops: int) -> str:
    path = shortest_path(GRAPH.edges, "Bee", target, int(max_hops))
    return " → ".join(path) if path else "No path within this hop limit."


if __name__ == "__main__":
    import gradio as gr

    gr.Interface(
        fn=show_path,
        inputs=[
            gr.Dropdown(["Flower", "Seed", "Pond"], value="Seed", label="Target from Bee"),
            gr.Slider(0, 4, value=2, step=1, label="Maximum hops"),
        ],
        outputs=gr.Textbox(label="Shortest connection"),
        title="GraphWeaver Entity Paths",
    ).launch()
