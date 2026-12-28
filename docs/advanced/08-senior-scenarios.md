# Advanced Module 08: Senior Python Scenarios

> **Status:** Written offline interview practice. These scenarios connect existing runnable foundation chapters with advanced guides; they are not production simulations.

## How to answer a senior scenario

Use this order before proposing tools:

1. Clarify users, data sensitivity, scale, latency/SLO, failure tolerance, and ownership.
2. State the current observable symptom and evidence you would collect.
3. Identify the invariant or public contract that cannot break.
4. Compare two viable designs on correctness, operational cost, reversibility, and delivery risk.
5. Give an incremental rollout, metrics, failure behavior, and rollback/forward-fix plan.
6. State what a local test can prove and what still needs integration/staging/production evidence.

## Bite-sized scenarios

### 1. An async API is slower after a new integration

**Prompt.** A FastAPI endpoint awaits several partner calls and p95 latency rises. What do you investigate and change?

**Model answer.** Trace request phases, outbound latency, connection pool wait, event-loop blocking, concurrency, retries, and downstream error rate. Use bounded concurrent tasks only for independent I/O, a single deadline budget, circuit/backpressure policy, and safe fallback if product allows it.

**Trade-offs.** Parallel calls reduce latency but increase partner load and failure combinations. A cache may help reads but adds staleness. Moving CPU parsing to processes helps only after measurement.

**Failure modes.** Blocking client in event loop, unlimited fanout, retry storm, orphaned task, timeout per call longer than request budget, and opaque errors.

**Study links.** [Chapter 07](../../chapters/07-asyncio-concurrency/README.md), [Module 03](03-asyncio-threads-processes.md), [Module 06](06-testing-types-observability.md).

### 2. Duplicate create requests cause duplicate business effects

**Prompt.** Mobile clients retry `POST /orders` after timeouts and duplicate orders appear.

**Model answer.** Define idempotency key scope, request fingerprint conflict rule, durable uniqueness/transaction boundary, accepted versus completed state, and retry response. Make downstream messages/effects deduplicable too.

**Trade-offs.** Synchronous creation simplifies response but may hold resources. An outbox/queue improves resilience but adds delivery/status design. Strict key reuse rejection protects intent but needs clear client contract.

**Failure modes.** In-memory key cache, key not scoped to actor, database write committed but response lost, duplicate queue delivery, and expiry shorter than client retry horizon.

**Study links.** [Module 04](04-postgresql-sqlalchemy-migrations.md), [Module 05](05-production-fastapi-security-contracts.md), [Module 03](03-asyncio-threads-processes.md).

### 3. A large-table schema migration is needed with no downtime

**Prompt.** Rename/reshape a field used by old and new API versions.

**Model answer.** Use expand–migrate–contract: additive schema, compatible dual read/write or fallback, bounded observed backfill, verification, enforcement, then removal after old code drains. State lock/retry/rollback policy.

**Trade-offs.** Temporary duplicate fields cost storage and code. Direct destructive migration is simpler only with accepted downtime and recovery.

**Failure modes.** Long lock, unbounded backfill transaction, incorrect default, migration and app deploy coupled, and rollback after old field removal.

**Study links.** [Chapter 09](../../chapters/09-sqlite-persistence/README.md), [Module 04](04-postgresql-sqlalchemy-migrations.md), [Module 07](07-packaging-performance-delivery.md).

### 4. Users can read another tenant’s task

**Prompt.** A task endpoint accepts `task_id` and checks only whether the caller is logged in.

**Model answer.** Derive actor and tenant from verified credentials, authorize the requested action against the resource and tenant-scoped query, decide 404/403 behavior, audit safely, and test direct-object-reference attempts.

**Trade-offs.** Central policy code aids consistency; resource-specific policy may need additional query/load cost. Cached claims improve speed but need freshness/revocation rules.

**Failure modes.** Trusting JSON `user_id`, unscoped repository query, role check without ownership, leaking existence through errors, and logging credentials.

**Study links.** [Chapter 10](../../chapters/10-fastapi/README.md), [Module 05](05-production-fastapi-security-contracts.md), [Module 02](02-data-structures-io-security.md).

### 5. Task-list endpoint exhausts memory and database connections

**Prompt.** A list API retrieves every task and serializes related data under load.

**Model answer.** Measure cardinality, query count, pool wait, response size, allocation, and p95. Add bounded pagination with stable cursor, select only needed fields, remove N+1 behavior, stream only when API/transport semantics support it, and size pool from database capacity.

**Trade-offs.** Eager loading reduces queries but may multiply rows. Pagination alters client contract. More pool connections can worsen database saturation.

**Failure modes.** Python-side slicing, offset at huge depth, lazy relation loop, unbounded response, connection held during serialization/outbound work.

**Study links.** [Chapter 04](../../chapters/04-iterators-generators/README.md), [Module 02](02-data-structures-io-security.md), [Module 04](04-postgresql-sqlalchemy-migrations.md).

### 6. A background worker occasionally sends duplicate notifications

**Prompt.** A queue can deliver the same message after worker restart.

**Model answer.** Accept at-least-once delivery, persist notification intent and idempotency key, make provider call/receipt reconciliation safe, use bounded retries/backoff/DLQ, expose attempt/delivery status, and protect preferences/PII.

**Trade-offs.** Exactly-once end-to-end is rarely available with external providers. Strong deduplication retention costs storage; shorter retention permits late replay duplicates.

**Failure modes.** Fire-and-forget request task, ACK before durable effect, provider timeout ambiguity, retry storm, and notification body in logs.

**Study links.** [Module 03](03-asyncio-threads-processes.md), [Module 05](05-production-fastapi-security-contracts.md), [Module 06](06-testing-types-observability.md).

### 7. An incident report says “the API was down” but logs are inconclusive

**Prompt.** Build an investigation and prevention plan.

**Model answer.** Establish timeline and user impact, correlate deploy/version/request IDs, distinguish error/latency/saturation/dependency signals, preserve safe evidence, mitigate/rollback, then add actionable metrics, traces, alerts, runbook, and regression tests.

**Trade-offs.** More telemetry costs money/privacy. Sampling reduces cost but can miss rare events. Alert sensitivity trades early warning for noise.

**Failure modes.** Success-only dashboards, per-user metric labels, no deploy marker, secrets in incident artifacts, and changing many variables during mitigation.

**Study links.** [Chapter 08](../../chapters/08-logging-testing/README.md), [Module 06](06-testing-types-observability.md), [Module 07](07-packaging-performance-delivery.md).

### 8. A team wants to “prove production readiness” with a local Docker run

**Prompt.** What can that validate and what remains?

**Model answer.** A local container can validate packaging, startup command, basic configuration, and some filesystem/signal assumptions. It cannot establish cloud IAM, TLS/proxy behavior, managed-database failover, multi-instance rate limits, autoscaling, network policy, production data size, or SLO capacity.

**Trade-offs.** Local reproducibility is valuable and low-cost; a target-environment test is more realistic but needs controlled infrastructure, data, and safety guardrails.

**Failure modes.** Secrets baked in image, root user, `localhost` assumptions, liveness tied to transient dependency failure, and confusing a successful demo with resilience evidence.

**Study links.** [Module 07](07-packaging-performance-delivery.md), [Module 05](05-production-fastapi-security-contracts.md), [Module 04](04-postgresql-sqlalchemy-migrations.md).

## Mock interview scorecard

After each scenario, mark whether you did all of the following:

- [ ] Asked for a contract, scale, and failure assumption before selecting a tool.
- [ ] Named a measurable signal before proposing an optimization.
- [ ] Compared at least one alternative on correctness and operational cost.
- [ ] Included authorization, input limits, and secret-safe telemetry where relevant.
- [ ] Described idempotency/retry or transaction behavior for state changes.
- [ ] Gave a reversible rollout and a stop/rollback condition.
- [ ] Said what the proposed local test cannot prove.

Use the concise answer prompts in [Senior Interview Playbook](../../SENIOR_INTERVIEW_PLAYBOOK.md) after completing this module.
