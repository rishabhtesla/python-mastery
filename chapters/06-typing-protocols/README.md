# Chapter 06: Typing, Generics and Protocols

## Runnable code

- [Chapter example](code/example.py)
- [Repository Protocol](../../src/python_mastery/core/repositories.py)
- [Tests](../../tests/test_core.py)

```bash
../../scripts/run-chapter 06-typing-protocols
```

Type hints document intent and enable static analysis, but Python still checks values at runtime only where code validates them. A Protocol defines a structural contract: any object with compatible `save` and `find` methods can act as TaskRepository without inheriting a base class.

## Break/fix

Depend directly on InMemoryTaskRepository in business code. Explain why SQLite or a test fake then requires changing the caller.
