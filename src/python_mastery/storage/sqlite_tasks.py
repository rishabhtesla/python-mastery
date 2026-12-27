from __future__ import annotations

import sqlite3
from pathlib import Path

from python_mastery.core.study_plan import StudyTask


class SqliteTaskRepository:
    """Small persistence adapter with parameterized SQL and transaction scopes."""

    def __init__(self, database_path: Path) -> None:
        self._database_path = database_path

    def initialize(self) -> None:
        with self._connect() as connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS study_task (
                    title TEXT PRIMARY KEY,
                    completed INTEGER NOT NULL CHECK (completed IN (0, 1))
                )
                """
            )

    def save(self, task: StudyTask) -> None:
        with self._connect() as connection:
            # Parameters prevent data values from changing SQL structure.
            connection.execute(
                "INSERT OR REPLACE INTO study_task(title, completed) VALUES (?, ?)",
                (task.title, int(task.completed)),
            )

    def find(self, title: str) -> StudyTask | None:
        with self._connect() as connection:
            row = connection.execute(
                "SELECT title, completed FROM study_task WHERE title = ?", (title,)
            ).fetchone()
        return None if row is None else StudyTask(title=row[0], completed=bool(row[1]))

    def _connect(self) -> sqlite3.Connection:
        return sqlite3.connect(self._database_path)
