"""Chapter 07 runnable example: concurrent independent coroutine composition."""

import asyncio
from decimal import Decimal

from python_mastery.core.async_quote import quote_total


async def tax(_: Decimal) -> Decimal:
    await asyncio.sleep(0.05)
    return Decimal("1.20")


async def shipping(_: Decimal) -> Decimal:
    await asyncio.sleep(0.05)
    return Decimal("3.00")


async def main() -> None:
    # quote_total schedules both operations together through gather. Awaiting tax
    # before even creating shipping would unnecessarily serialize their latency.
    total = await quote_total(Decimal("10.00"), tax, shipping)
    print(f"quote={total}")


if __name__ == "__main__":
    asyncio.run(main())
