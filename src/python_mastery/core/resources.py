from __future__ import annotations

from collections.abc import Callable, Iterator
from contextlib import contextmanager
from functools import wraps
from time import perf_counter
from typing import ParamSpec, TypeVar


P = ParamSpec("P")
R = TypeVar("R")


def measured(clock: Callable[[], float] = perf_counter) -> Callable[[Callable[P, R]], Callable[P, tuple[R, float]]]:
    """Decorator factory that keeps timing policy separate from business code."""
    def decorate(function: Callable[P, R]) -> Callable[P, tuple[R, float]]:
        @wraps(function)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> tuple[R, float]:
            started = clock()
            result = function(*args, **kwargs)
            return result, clock() - started
        return wrapper
    return decorate


@contextmanager
def temporary_environment(environment: dict[str, str], name: str, value: str) -> Iterator[None]:
    """Restore a mapping entry even when the with-block raises an exception."""
    previous = environment.get(name)
    environment[name] = value
    try:
        yield
    finally:
        if previous is None:
            environment.pop(name, None)
        else:
            environment[name] = previous
