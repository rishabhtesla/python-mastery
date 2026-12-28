# Python Advanced Modules

These are offline-first, bite-sized learning guides for the scope after the runnable foundation chapters. They live under `docs/advanced` rather than `chapters` intentionally: `scripts/verify-all` defines every top-level `chapters/*` directory as a full runnable chapter with code, tests, exercises, solutions, interview notes, and review cards. These guides do **not** pretend to satisfy that runnable-chapter contract.

## Version and lab boundary

- The repository declares **Python 3.12+** in [pyproject.toml](../../pyproject.toml). Explanations assume that baseline.
- Existing runnable material remains Chapters 01–10, the package under `src/python_mastery`, and `tests/`.
- PostgreSQL, SQLAlchemy, Alembic, Docker, Kubernetes, cloud accounts, and deployment infrastructure are **not** dependencies or runnable labs in this repository. Their modules explain contracts and local preparation only.
- A local unit test, mock, or single-process simulation is useful evidence for a component contract. It does not prove cloud behavior, cross-instance coordination, provider security, or production capacity.

## Study order

1. [01 Execution and object model](01-execution-object-model.md)
2. [02 Data structures, I/O, and security](02-data-structures-io-security.md)
3. [03 Asyncio, threads, and processes](03-asyncio-threads-processes.md)
4. [04 PostgreSQL, SQLAlchemy, and migrations](04-postgresql-sqlalchemy-migrations.md)
5. [05 Production FastAPI, security, and API contracts](05-production-fastapi-security-contracts.md)
6. [06 Testing, type checking, and observability](06-testing-types-observability.md)
7. [07 Packaging, performance, and delivery](07-packaging-performance-delivery.md)
8. [08 Senior scenarios](08-senior-scenarios.md)

Use [Coverage Map](../../COVERAGE_MAP.md) to connect a common interview topic to one guide and the runnable foundation. Use [Senior Interview Playbook](../../SENIOR_INTERVIEW_PLAYBOOK.md) for concise answer practice, and [PROGRESS.md](../../PROGRESS.md) for learner-owned checkpoints.

## How to use a guide

For every bite-sized lesson:

1. Read the contract and draw the state or request boundary.
2. Give the model answer aloud before reading the failure modes.
3. Perform the offline exercise on paper or in a scratch file that is not claimed as a repository lab.
4. Write down the trade-off you would choose under one changed constraint.
5. Revisit the checkpoint after one day, one week, and one month.
