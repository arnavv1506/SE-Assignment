# Lab 7 — Fuzz Testing

This folder demonstrates property-based testing on untrusted bus telemetry. Hypothesis generates edge cases beyond the hand-picked examples in Lab 6.

## Run

```sh
python -m pip install pytest hypothesis
python -m pytest
```

The parser returns safe results for malformed JSON, wrong field types, invalid coordinates and passenger counts. Update the reflection and attach genuine handout evidence after running the tests.
