# GraphWeaver

An entity-first GraphRAG reference that traverses typed relationships to assemble explainable multi-hop context before generation.

## Run

```bash
python demo.py
python -m pytest -q
```

The dependency-free core makes traversal behavior easy to test. A production version can use Neo4j, automated entity/relation extraction, community summaries, access controls, and LLM synthesis with fact-level citations.

## Find an entity path

Run `python entity_path.py` to explore a two-hop connection. In Python, pass `graph.edges`, two entity names, and an optional hop limit to `shortest_path`. Traversal follows the existing graph links in either direction. Paths show connectivity. Use the original facts to check the meaning and direction of a relationship. The function returns `None` if the entities cannot be connected within the limit.

- [Kaggle notebook draft](kaggle/entity_paths.ipynb) runs offline with a small synthetic graph.
- [Hugging Face Space draft](hf_space/) lets readers compare hop limits.

Run the path tests with `python -m unittest -v test_entity_path.py`.
