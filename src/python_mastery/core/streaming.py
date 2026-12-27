from __future__ import annotations

from collections.abc import Iterable, Iterator
from typing import TypeVar


T = TypeVar("T")


def batches(values: Iterable[T], size: int) -> Iterator[tuple[T, ...]]:
    """Yield bounded batches without materializing the complete input."""
    if size <= 0:
        raise ValueError("size must be positive")

    iterator = iter(values)
    while True:
        batch: list[T] = []
        for _ in range(size):
            try:
                batch.append(next(iterator))
            except StopIteration:
                break
        if not batch:
            return
        # A tuple tells consumers this yielded batch is a stable snapshot.
        yield tuple(batch)
