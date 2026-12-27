# Chapter 02: Functions and Error Boundaries

## Runnable code

- [Chapter example](code/example.py)
- [Canonical error translation](../../src/python_mastery/core/money.py)
- [Tests](../../tests/test_core.py)

```bash
../../scripts/run-chapter 02-functions-and-errors
```

Functions should validate inputs at their boundary and raise or return errors that callers can act on. `Money.from_text` translates Decimal parsing failures to a stable ValueError with the original exception as cause.

## Break/fix

Catch every exception and return zero. Explain how this hides malformed input and turns a failure into a false successful business value.
