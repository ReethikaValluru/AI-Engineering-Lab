"""Gradio explorer for a synthetic school graph."""

from demo import KnowledgeGraph

SCHOOL = KnowledgeGraph()
SCHOOL.add_fact("Chess club", "meets in", "Room 8")
SCHOOL.add_fact("Room 8", "is on", "First floor")


def find_facts(entity: str, include_neighbors: bool) -> list[str]:
    return SCHOOL.neighborhood(entity, depth=int(include_neighbors))


if __name__ == "__main__":
    import gradio as gr

    gr.Interface(
        fn=find_facts,
        inputs=[
            gr.Dropdown(["Chess club", "Room 8", "First floor"], value="Room 8", label="Entity"),
            gr.Checkbox(label="Include facts attached to neighbours"),
        ],
        outputs=gr.JSON(label="Related facts"),
        title="GraphWeaver school graph",
    ).launch()
