"""Chapter 05 runnable examples: a decorator and guaranteed cleanup."""

from collections.abc import Iterator

from python_mastery.core.resources import measured, temporary_environment


@measured()
def calculate_total(values: list[int]) -> int:
    return sum(values)


def main() -> None:
    total, elapsed = calculate_total([1, 2, 3])
    print(f"total={total}, elapsed-nonnegative={elapsed >= 0}")

    environment = {"MODE": "production"}
    try:
        with temporary_environment(environment, "MODE", "test"):
            print(f"inside={environment['MODE']}")
            raise RuntimeError("controlled failure")
    except RuntimeError:
        pass
    print(f"restored={environment['MODE']}")


if __name__ == "__main__":
    main()
