# GraphWeaver

An entity-first GraphRAG reference that traverses typed relationships to assemble explainable multi-hop context before generation.

## Run

```bash
python demo.py
python -m pytest -q
```

The dependency-free core makes traversal behavior easy to test. A production version can use Neo4j, automated entity/relation extraction, community summaries, access controls, and LLM synthesis with fact-level citations.

## Explore incoming relationships

A depth of zero returns every fact attached directly to the requested entity.
Facts retain their original subject and object order. Higher depths visit
neighbouring entities and return each fact once.

Import `kaggle_incoming_facts.ipynb` and run its cells to try a synthetic
school graph. For a Gradio Space, copy `app.py` and `demo.py` to its root
and use `hugging-face-space.md` as the root `README.md`.
