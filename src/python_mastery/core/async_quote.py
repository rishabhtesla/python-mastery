from __future__ import annotations

import asyncio
from collections.abc import Awaitable, Callable
from decimal import Decimal


AsyncCharge = Callable[[Decimal], Awaitable[Decimal]]


async def quote_total(subtotal: Decimal, tax: AsyncCharge, shipping: AsyncCharge) -> Decimal:
    """Compose independent I/O-like charges without serial await latency."""
    if subtotal < Decimal("0"):
        raise ValueError("subtotal must not be negative")

    # gather schedules both coroutines before awaiting either result. If either
    # fails, its exception remains visible instead of becoming a silent fallback.
    tax_amount, shipping_amount = await asyncio.gather(tax(subtotal), shipping(subtotal))
    return subtotal + tax_amount + shipping_amount
