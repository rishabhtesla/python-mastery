# Chapter 08: Logging and Testing

Tests should verify contracts, invariants and failure paths, not merely execute code. The project uses pytest for concise assertions and dependency substitution. Production logs should record operation context without secrets, then support correlation across requests.

## Break/fix

Remove the invalid-input test from the FastAPI endpoint. Send an empty title and observe why happy-path-only testing misses the public contract.
