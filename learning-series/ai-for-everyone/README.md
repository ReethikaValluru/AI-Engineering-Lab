# AI for Everyone — Kids & Non-Technical Learning Series

A zero-jargon-first learning path that explains artificial intelligence through familiar examples, tiny experiments, and safe, dependency-free Python programs.

## Learning path

| Lesson | Concept | Executable lab |
|---|---|---|
| 01 | AI, automation, and ordinary software | `examples/01_rules_vs_learning.py` |
| 02 | How machines learn from labeled examples | `examples/02_tiny_classifier.py` |
| 03 | Similarity, features, and nearest neighbors | `examples/03_similarity_machine.py` |
| 04 | Generative AI and next-token prediction | `examples/04_tiny_text_generator.py` |
| 05 | Responsible AI, bias, privacy, and verification | `examples/05_responsible_ai_audit.py` |
| 06 | Recommendation relevance and diversity | `examples/06_book_recommendations.py` |

## Run

```bash
python examples/01_rules_vs_learning.py
python examples/02_tiny_classifier.py
python examples/03_similarity_machine.py
python examples/04_tiny_text_generator.py
python examples/05_responsible_ai_audit.py
python examples/06_book_recommendations.py
python -m unittest discover -s tests -v
```

No API key, GPU, cloud account, or third-party package is required.

## Website

Interactive explanations and activities: [reethika.in/ai-for-everyone](https://reethika.in/ai-for-everyone)

## Teaching contract

- explain the idea before naming the technical term
- use observable inputs and outputs
- separate prediction from certainty
- disclose limitations and failure modes
- never encourage children to provide private information to an AI system

## Book recommendation experiment

The toy catalogue ranks matches by shared tags, excludes seen and unrelated books, and optionally promotes the first result from each genre. Compare results with and without diversity; variety can reduce the relevance score of the second result. It does not learn preferences or guarantee satisfaction.

- Kaggle-ready standalone notebook: `notebooks/book_recommendations.ipynb`.
- Optional Gradio Space: `space/app.py`, with deployment instructions in `space/README.md`.
