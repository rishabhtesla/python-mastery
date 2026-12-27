# Python Glossary

## Mutable object

An object whose observable state can change after construction, such as a list, dictionary or ordinary dataclass instance.

## Iterator

An object that produces values one at a time through `__next__` until `StopIteration`.

## Generator

A concise way to create an iterator using `yield`; it suspends local state between values.

## Context manager

An object or generator that defines setup and guaranteed cleanup around a `with` block.

## Protocol

A structural typing contract. A value satisfies a protocol when it has the required methods/attributes, even without inheritance.

## Coroutine

An awaitable computation defined with `async def`. It starts executing only when awaited or scheduled as a task.
