# VisionRAG

A compact multimodal retrieval pipeline that fuses document text with image-derived labels using reciprocal-rank fusion and returns traceable citations.

## Architecture

1. Normalize text and visual metadata into independent retrieval views.
2. Rank each view and combine results with reciprocal-rank fusion.
3. Return matching evidence IDs and fusion scores.

## Run

```bash
python demo.py
python -m pytest -q
```

Production extensions: replace lexical scoring with CLIP/text embeddings, store vectors in OpenSearch or pgvector, and connect a vision-language model for chart and image understanding.

## Try a query with no match

A retrieval view contributes only assets with matching words. When neither
view finds a match, VisionRAG returns empty citation and score lists.

Import `kaggle_evidence_matches.ipynb` to compare synthetic queries. For a
Gradio Space, copy `app.py` and `demo.py` to the root and use
`hugging-face-space.md` as the root `README.md`.
