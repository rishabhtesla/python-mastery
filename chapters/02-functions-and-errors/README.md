# Chapter 02: Functions and Error Boundaries

Functions should validate inputs at their boundary and raise or return errors that callers can act on. `Money.from_text` translates Decimal parsing failures to a stable ValueError with the original exception as cause.

## Break/fix

Catch every exception and return zero. Explain how this hides malformed input and turns a failure into a false successful business value.
