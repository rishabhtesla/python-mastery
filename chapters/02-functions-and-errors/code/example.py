"""Chapter 02 runnable example: validation and exception translation."""

from python_mastery.core.money import Money


def parse_amount(raw: str) -> Money:
    """Expose one stable application error while preserving the parse cause."""
    try:
        return Money.from_text(raw)
    except ValueError as cause:
        raise ValueError(f"request amount is invalid: {raw!r}") from cause


def main() -> None:
    print(parse_amount("12.50"))
    try:
        parse_amount("twelve")
    except ValueError as error:
        print(f"handled={error}")
        print(f"original-cause={type(error.__cause__).__name__}")


if __name__ == "__main__":
    main()
