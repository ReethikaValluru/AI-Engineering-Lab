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

## Run

```bash
python examples/01_rules_vs_learning.py
python examples/02_tiny_classifier.py
python examples/03_similarity_machine.py
python examples/04_tiny_text_generator.py
python examples/05_responsible_ai_audit.py
python -m unittest discover -s tests -v
```

No API key, GPU, cloud account, or third-party package is required.

### Compare two ways to pick the next word

```bash
python examples/04_tiny_text_generator.py --strategy sample --seed 0
python examples/04_tiny_text_generator.py --strategy greedy
```

Sampling draws from the observed words, so a word seen twice has twice the
chance of one seen once. Greedy mode picks the most frequent word at each step
and breaks ties by first appearance in the training examples.

Try the [offline notebook](kaggle/next_word_choices.ipynb) or reuse the
[Gradio Space draft](hf_space/README.md). The same ideas are explained in
[Pick the Front-Runner Each Time](https://reethika.in/ai-for-everyone#always-pick-the-highest-scoring-word)
and [Give Likely Words More Tickets](https://reethika.in/ai-for-everyone#draw-a-word-from-weighted-tickets).

## Website

Interactive explanations and activities: [reethika.in/ai-for-everyone](https://reethika.in/ai-for-everyone)

## Teaching contract

- explain the idea before naming the technical term
- use observable inputs and outputs
- separate prediction from certainty
- disclose limitations and failure modes
- never encourage children to provide private information to an AI system
