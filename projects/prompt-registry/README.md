# PromptRegistry

**PromptOps** reference implementation with a deterministic execution harness, typed data contracts, production architecture, acceptance criteria, and zero-credential local verification.

## Architecture

1. immutable artifacts
2. typed compiler
3. cohort allocator
4. outcome store
5. promotion service

## API contract

`POST /v1/prompts/render`

The executable reference exposes `run_pipeline(name: str, user_id: str) -> dict`. The deterministic adapter isolates core orchestration semantics; replace in-memory primitives with the production services defined above without changing the contract.

## Working demo

```bash
python demo.py
python -m unittest -v test_demo.py
```

## Acceptance metrics

- quality delta
- conversion lift
- sample-ratio mismatch
- cost delta

## Production hardening

Instrument OpenTelemetry spans, enforce schema validation and tenant isolation, add bounded retries and circuit breakers, persist versioned artifacts, execute adversarial evaluation, and gate promotion on statistical thresholds.

## Namespaced prompt keys

Keys such as `support:reply` participate in the artifact hash. The registry
returns the prompt body directly so the key cannot change the rendered text.

- Import `kaggle_prompt_keys.ipynb` and run both code cells to compare synthetic keys.
- For a Gradio Space, use `app.py` and `demo.py` at the root and copy
  `hugging-face-space.md` to `README.md`.
