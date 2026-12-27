from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, InvalidOperation


@dataclass(frozen=True, slots=True)
class Money:
    """Immutable monetary value with an explicit Decimal-based invariant."""

    amount: Decimal

    def __post_init__(self) -> None:
        if not self.amount.is_finite():
            raise ValueError("amount must be finite")

    @classmethod
    def from_text(cls, raw: str) -> "Money":
        try:
            return cls(Decimal(raw))
        except (InvalidOperation, TypeError) as cause:
            raise ValueError(f"invalid monetary amount: {raw!r}") from cause

    def add(self, other: "Money") -> "Money":
        return Money(self.amount + other.amount)

    def percentage_discount(self, rate: Decimal) -> "Money":
        if rate < Decimal("0") or rate > Decimal("1"):
            raise ValueError("rate must be between zero and one")
        return Money(self.amount * (Decimal("1") - rate))
