# NarrowTune

**Domain small model** reference implementation with a deterministic execution harness, typed data contracts, production architecture, acceptance criteria, and zero-credential local verification.

## Architecture

1. curated corpus
2. QLoRA adapter
3. preference alignment
4. quantization
5. benchmark service

## API contract

`POST /v1/classify`

The executable reference exposes `run_pipeline(text: str) -> dict`. The deterministic adapter isolates core orchestration semantics; replace in-memory primitives with the production services defined above without changing the contract.

## Working demo

```bash
python demo.py
python benchmark.py
python -m unittest -v test_demo.py
```

The benchmark compares the keyword demo with a baseline that always guesses
the common category. It reports overall accuracy and F1 for each label. Macro F1 gives
each label equal weight, including labels that appear only in the predictions.
The synthetic ticket scores illustrate the measures on a small example.

Try the [offline notebook](kaggle/rare_ticket_metrics.ipynb) or reuse the
[Gradio Space draft](hf_space/README.md).

## Acceptance metrics

- macro F1
- calibration error
- tokens/s
- quality/dollar

## Production hardening

Instrument OpenTelemetry spans, enforce schema validation and tenant isolation, add bounded retries and circuit breakers, persist versioned artifacts, execute adversarial evaluation, and gate promotion on statistical thresholds.
