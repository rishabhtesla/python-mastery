# Advanced Module 04: PostgreSQL, SQLAlchemy, and Migrations

> **Status:** Written offline guide. The runnable persistence material is SQLite-only in [Chapter 09](../../chapters/09-sqlite-persistence/README.md).
>
> **Lab boundary:** PostgreSQL, SQLAlchemy, Alembic, a database container, and their drivers are not declared dependencies in [pyproject.toml](../../pyproject.toml). This repository has no configured local database lab. Do not claim these exercises were run locally.

## Module contract

Describe a production relational-data boundary: transaction scope, isolation, connection lifecycle, schema evolution, query behavior, and operational rollback. Separate database guarantees from ORM convenience.

## Bite-sized lessons

### 1. Model transactions around a business invariant

**Contract.** A transaction groups reads/writes whose correctness depends on all-or-nothing outcome under a stated isolation level and retry policy.

**Model answer.** “I make the business invariant explicit, use one short transaction to check and write it, handle expected constraint failures, and retry only errors whose transaction can safely be replayed.”

**Trade-offs.** Stronger isolation can prevent anomalies but reduce concurrency or require retries. Application-side checks improve messages but cannot replace a database uniqueness/foreign-key constraint.

**Failure modes.** Long transactions around network calls, read-check-write races without constraints/locking, retrying non-idempotent side effects, and assuming every engine has the same default isolation.

**Offline practice.** Model “one active enrollment per user and course.” Name the unique constraint, transaction steps, user-facing conflict response, and retry rule.

### 2. Treat a session/unit of work as request-scoped, not global

**Contract.** An ORM session/unit of work tracks identity, changes, flushes, and transaction state. It must not become a cross-request mutable singleton.

**Model answer.** “I create a session at the request or job boundary, commit or roll back exactly once, close it in cleanup, and pass repositories/services rather than a global session.”

**Trade-offs.** ORM mapping expresses domain relationships and unit-of-work batching. SQL/Core expressions can make explicit queries and bulk operations clearer. Both still require transaction and query-plan awareness.

**Failure modes.** Reusing one session across concurrent requests, lazy-loading after session close, accidental autoflush during a query, and hiding transaction ownership in a repository method.

**Offline practice.** Draw endpoint → service → repository boundaries. Mark exactly who owns session creation, transaction commit, rollback, and close on validation failure and database failure.

### 3. Avoid N+1 and unbounded query shape

**Contract.** A list endpoint has bounded page size and deliberate loading strategy for related records. Query count and result cardinality are observable performance properties.

**Model answer.** “I first inspect the generated SQL and query count. For a known relation I choose an explicit join/eager-load strategy, paginate at the database, select only needed columns, and verify the plan against representative data.”

**Trade-offs.** Joining reduces round trips but can multiply rows. Select-in loading can avoid row explosion but adds a bounded second query. Denormalization speeds reads at write/consistency cost.

**Failure modes.** Lazy access inside a serialization loop, offset pagination at huge offsets, fetching all rows then slicing in Python, and adding indexes without examining write cost or query plan.

**Offline practice.** For `/tasks?owner=...`, define cursor fields, sort order, selected columns, relations, max page size, and an index hypothesis. State what `EXPLAIN` must confirm.

### 4. Connection pools are finite resources

**Contract.** A pool bounds database connections per process. Every checkout has a timeout and every connection returns promptly after short work.

**Model answer.** “I size pool limits from database capacity and process count, measure checkout wait, and never hold a connection during remote calls or user think time.”

**Trade-offs.** Larger pools can reduce local wait but overwhelm the database. Smaller pools impose backpressure but reveal saturation sooner.

**Failure modes.** Number of application workers multiplied by pool size exceeding database capacity, leaked sessions, stale connections, blocking database drivers in an async endpoint, and treating pool exhaustion as a random timeout.

**Offline practice.** Given four app processes and database budget of 40 application connections, allocate an initial pool and overflow budget, then describe which metrics would force a change.

### 5. Migrations are an expand–migrate–contract process

**Contract.** Schema changes preserve compatibility across the old and new application versions during rollout and rollback.

**Model answer.** “For a breaking change I expand first with nullable/new columns or compatible writes, backfill in bounded observable batches, switch reads/writes after verification, then contract only after old code is gone.”

**Trade-offs.** A phased migration costs temporary schema/data duplication. A one-step destructive migration is simpler only when exclusive downtime and recovery have been accepted.

**Failure modes.** Adding a non-null column with expensive default to a large table without plan, relying blindly on autogeneration, mixing schema/data/backfill in one irreversible deployment, and no rollback/forward-fix plan.

**Offline practice.** Plan a rename from `title` to `display_title` for a large table. Include application compatibility, backfill batches, verification query, release order, and eventual removal.

### 6. Locking, retries, and idempotency belong together

**Contract.** Concurrent operations need a chosen coordination mechanism: constraint, optimistic version, row lock, serializable retry, or idempotency key.

**Model answer.** “I prefer a database constraint for simple uniqueness, optimistic versioning for conflicting edits, and row locking only for short critical sections. A retry has an idempotency boundary so it cannot duplicate an external effect.”

**Trade-offs.** Optimistic control performs well with rare conflict; locks simplify a critical section but reduce concurrency and can deadlock. Serializable transactions offer strong semantics with retry cost.

**Failure modes.** Deadlock retry without bounded attempts/jitter, lock ordering inconsistency, doing network I/O under lock, and treating a generated UUID as sufficient idempotency without durable uniqueness.

**Offline practice.** Compare two users editing the same task and two requests creating the same payment. Choose a coordination mechanism for each and justify the difference.

## Local lab status

No command in this repository starts PostgreSQL, applies Alembic migrations, or exercises SQLAlchemy. The SQLite tests prove only the current SQLite repository contract. They do not prove PostgreSQL isolation, pool behavior, migration locking, driver behavior, or cloud database recovery.

## Interview checkpoint

**Prompt:** “How would you add a required column to a large production table?”

Lead with compatibility, not DDL syntax: expand schema, deploy dual-compatible code, backfill in controlled batches, validate, enforce non-null/constraint, then remove legacy support after rollout. Ask about traffic, table size, acceptable locks, rollback, and data correctness.
