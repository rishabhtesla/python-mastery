# Commenting Guide

Comments should explain Python-specific risks such as mutation aliases, exception translation, coroutine cancellation, transaction boundaries or context-manager cleanup.

```python
# A copy prevents the caller from mutating the task list after the plan is
# validated. Keeping the original list would bypass this object's invariant.
self._tasks = tuple(tasks)
```

Avoid comments that merely narrate syntax such as `# return the task` before `return task`.
