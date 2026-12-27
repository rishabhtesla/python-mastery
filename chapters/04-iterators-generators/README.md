# Chapter 04: Iterators and Generators

## Runnable code

- [Chapter example](code/example.py)
- [Batch generator](../../src/python_mastery/core/streaming.py)
- [Tests](../../tests/test_language_features.py)

```bash
../../scripts/run-chapter 04-iterators-generators
```

A generator yields values lazily and retains only current execution state. `batches` consumes only enough input to produce the next batch, which matters for files, streams and large query results.

## Break/fix

Replace generator batching with `list(values)` first. Explain memory impact for a million-item input and loss of streaming behavior.
