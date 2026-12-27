"""Chapter 01 runnable examples: binding, mutation, Decimal, and immutable values."""

from decimal import Decimal

from python_mastery.core.money import Money


def demonstrate_aliasing() -> None:
    original = ["Java"]
    alias = original  # Assignment binds a second name to the same list object.
    alias.append("Python")
    print(f"same object={original is alias}, original={original}")


def demonstrate_money() -> None:
    # Construct Decimal from text. Constructing from a binary float can preserve
    # the float's approximation instead of the intended decimal value.
    price = Money.from_text("19.99")
    discounted = price.percentage_discount(Decimal("0.10"))
    print(f"price={price.amount}, discounted={discounted.amount}")


if __name__ == "__main__":
    demonstrate_aliasing()
    demonstrate_money()
