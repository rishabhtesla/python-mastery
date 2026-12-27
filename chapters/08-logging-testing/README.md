# Chapter 08: Logging and Testing

## Runnable code

- [Logging example](code/example.py)
- [Core tests](../../tests/test_core.py)
- [Language feature tests](../../tests/test_language_features.py)
- [API tests](../../tests/test_api.py)

```bash
../../scripts/run-chapter 08-logging-testing
```

Tests should verify contracts, invariants and failure paths, not merely execute code. The project uses pytest for concise assertions and dependency substitution. Production logs should record operation context without secrets, then support correlation across requests.

## Break/fix

Remove the invalid-input test from the FastAPI endpoint. Send an empty title and observe why happy-path-only testing misses the public contract.
