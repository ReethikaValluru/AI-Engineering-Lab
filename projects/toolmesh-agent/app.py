"""Explore synthetic tool execution traces with Gradio."""

from demo import Agent, Tool


def simulate(fail: bool) -> dict:
    def lookup():
        if fail:
            raise ValueError("synthetic lookup failure")
        return "Found a book"

    agent = Agent([Tool("lookup", lookup)])
    try:
        result = agent.call("lookup")
    except ValueError:
        result = None
    return {"result": result, "trace": agent.trace}


if __name__ == "__main__":
    import gradio as gr

    gr.Interface(
        fn=simulate,
        inputs=gr.Checkbox(label="Simulate a lookup failure"),
        outputs=gr.JSON(label="Result and trace"),
        title="ToolMesh trace explorer",
    ).launch()
