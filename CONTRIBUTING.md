# Contributing to AI Engineering Lab

Thank you for helping improve these AI engineering reference systems.

## Before you start

- Read the project-specific `README.md` and follow its setup instructions.
- Check existing issues and pull requests to avoid duplicate work.
- Keep each contribution focused on one project or concern.
- Never commit credentials, API keys, customer data, or proprietary documents.

## Good contribution types

- Fix a reproducible bug or broken example.
- Improve documentation, diagrams, or setup clarity.
- Add focused tests for an existing behavior.
- Improve deterministic, credential-free demos.
- Strengthen validation, safety checks, observability, or accessibility.

## Project expectations

Each project should remain:

- runnable without cloud credentials by default;
- deterministic enough for repeatable tests;
- documented with a clear purpose, architecture, and run commands;
- covered by relevant tests where practical.

## Pull request checklist

1. Explain the problem and the proposed change.
2. Keep the diff small and scoped.
3. Run the project’s documented checks, such as:

   ```bash
   python -m pytest -q
   ```

4. State what you tested and any limitations.
5. Update documentation when behavior, setup, or outputs change.

## Reporting an issue

Include the project path, expected behavior, actual behavior, reproduction steps, environment details, and any relevant error output. Remove sensitive information before posting.
