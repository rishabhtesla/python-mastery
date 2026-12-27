"""Chapter 08 runnable example: contextual logging without secrets."""

import logging


def configure_logging() -> logging.Logger:
    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s operation=%(operation)s task_id=%(task_id)s message=%(message)s",
    )
    return logging.getLogger("python-mastery")


def main() -> None:
    logger = configure_logging()
    # `extra` provides searchable fields. Never place passwords, access tokens,
    # or unbounded request bodies in these values.
    logger.info(
        "task completed",
        extra={"operation": "complete_task", "task_id": "T-42"},
    )


if __name__ == "__main__":
    main()
