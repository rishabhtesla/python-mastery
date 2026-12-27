# Chapter 05: Decorators and Context Managers

Decorators wrap callable behavior; context managers guarantee cleanup around a scope. The timing decorator uses `wraps` to retain function metadata. The context manager restores the environment mapping even when the block raises.

## Break/fix

Remove `finally` from temporary_environment. Raise inside the block and observe leaked environment state.
