# Chapter 07: Asyncio and Concurrency

## Runnable code

- [Chapter example](code/example.py)
- [Async quote implementation](../../src/python_mastery/core/async_quote.py)
- [Tests](../../tests/test_language_features.py)

```bash
../../scripts/run-chapter 07-asyncio-concurrency
```

Coroutines are awaitable computations; they run when awaited or scheduled. `quote_total` uses `asyncio.gather` so tax and shipping start before either is awaited. This suits I/O-like waiting, not CPU-bound work.

## Break/fix

Await tax before starting shipping. Compare the serial sequence with gather and explain latency impact. Then raise from one charge and observe exception propagation.
