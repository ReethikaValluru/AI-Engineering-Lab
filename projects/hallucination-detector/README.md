# ClaimGuard

**Factuality verification** reference implementation with a deterministic execution harness, typed data contracts, production architecture, acceptance criteria, and zero-credential local verification.

## Architecture

1. claim segmentation
2. evidence retrieval
3. NLI scoring
4. authority weighting
5. policy gate

## API contract

`POST /v1/verify`

The executable reference exposes `run_pipeline(answer: str, evidence: str) -> dict`. The deterministic adapter isolates core orchestration semantics; replace in-memory primitives with the production services defined above without changing the contract.

## Working demo

```bash
python demo.py
python -m unittest -v test_demo.py
```

## Acceptance metrics

- unsupported-claim recall
- precision
- AUROC
- false-block rate

## Production hardening

Instrument OpenTelemetry spans, enforce schema validation and tenant isolation, add bounded retries and circuit breakers, persist versioned artifacts, execute adversarial evaluation, and gate promotion on statistical thresholds.

## Numeric evidence check

A claim goes to review when a written number is absent from the supplied
evidence. The report lists those values in `missing_numbers`. Decimal points
inside numbers stay in the same claim. Matching uses literal written forms,
so `2.50` and `2.5` differ. A matching number anywhere in the evidence does
not establish that it refers to the same fact.

Import `kaggle_numeric_claims.ipynb` to run the synthetic examples without
dependencies. For a Gradio Space, copy `app.py` and `demo.py` into the Space
and use `hugging-face-space.md` as its root `README.md`.
