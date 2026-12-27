# Chapter 05: Decorators and Context Managers

## Runnable code

- [Chapter example](code/example.py)
- [Decorator and context manager](../../src/python_mastery/core/resources.py)
- [Tests](../../tests/test_language_features.py)

```bash
../../scripts/run-chapter 05-decorators-context-managers
```

Decorators wrap callable behavior; context managers guarantee cleanup around a scope. The timing decorator uses `wraps` to retain function metadata. The context manager restores the environment mapping even when the block raises.

## Break/fix

Remove `finally` from temporary_environment. Raise inside the block and observe leaked environment state.
