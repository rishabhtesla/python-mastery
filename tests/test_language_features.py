from __future__ import annotations

import asyncio
from decimal import Decimal

import pytest

from python_mastery.core.async_quote import quote_total
from python_mastery.core.resources import measured, temporary_environment
from python_mastery.core.streaming import batches


def test_generator_yields_bounded_snapshots_without_materializing_input() -> None:
    consumed: list[int] = []

    def source() -> object:
        for value in range(5):
            consumed.append(value)
            yield value

    iterator = batches(source(), 2)
    assert next(iterator) == (0, 1)
    assert consumed == [0, 1]
    assert list(iterator) == [(2, 3), (4,)]


def test_decorator_preserves_result_and_uses_injected_clock() -> None:
    ticks = iter([10.0, 10.25])

    @measured(clock=lambda: next(ticks))
    def add(left: int, right: int) -> int:
        return left + right

    assert add(2, 3) == (5, 0.25)


def test_context_manager_restores_environment_after_error() -> None:
    environment = {"MODE": "production"}
    with pytest.raises(RuntimeError):
        with temporary_environment(environment, "MODE", "test"):
            assert environment["MODE"] == "test"
            raise RuntimeError("intentional")
    assert environment == {"MODE": "production"}


def test_async_quote_runs_independent_charges() -> None:
    async def tax(_: Decimal) -> Decimal:
        await asyncio.sleep(0)
        return Decimal("1.20")

    async def shipping(_: Decimal) -> Decimal:
        await asyncio.sleep(0)
        return Decimal("3.00")

    assert asyncio.run(quote_total(Decimal("10.00"), tax, shipping)) == Decimal("14.20")


def test_async_quote_rejects_negative_subtotal() -> None:
    async def zero(_: Decimal) -> Decimal:
        return Decimal("0")

    with pytest.raises(ValueError, match="subtotal"):
        asyncio.run(quote_total(Decimal("-1"), zero, zero))
