"""Chapter 04 runnable example: lazy production and bounded batching."""

from collections.abc import Iterator

from python_mastery.core.streaming import batches


def observable_source() -> Iterator[int]:
    for value in range(7):
        print(f"producing={value}")
        yield value


def main() -> None:
    grouped = batches(observable_source(), size=3)
    print(f"first-batch={next(grouped)}")
    print("Only the first three values were consumed before this line.")
    print(f"remaining-batches={list(grouped)}")


if __name__ == "__main__":
    main()
