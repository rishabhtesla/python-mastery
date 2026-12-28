# Python Learning Progress

This tracker records learner mastery, not repository implementation status. All learner boxes start unchecked. The project currently has 10 runnable foundation chapters; advanced material under `docs/advanced` is written guidance and intentionally not a configured service, cloud, or container lab.

## Start-of-cycle checks

- [ ] Run `./scripts/doctor` with the repository virtual environment.
- [ ] Run `./scripts/test` and note the test result before studying.
- [ ] Run `./scripts/run-examples` and distinguish demonstration output from test coverage.
- [ ] Read [STUDY_METHOD.md](STUDY_METHOD.md) and schedule one-day, one-week, and one-month review.
- [ ] Give one 30-second and one two-minute response from [Senior Interview Playbook](SENIOR_INTERVIEW_PLAYBOOK.md).

## Runnable foundation chapters

Check each item only after reading the chapter, running its example/tests, doing the break/fix thought experiment, and explaining the linked interview card aloud.

### Chapter 01 — Data model and types

- [ ] Explain names, aliases, mutability, `Decimal`, and value-object invariants.
- [ ] Run the chapter example and core tests.
- [ ] Predict a mutation alias and a floating-point money failure.

### Chapter 02 — Functions and errors

- [ ] State input validation and exception-translation boundary.
- [ ] Run the chapter example and core tests.
- [ ] Explain why swallowing malformed input as zero violates the contract.

### Chapter 03 — OOP and dataclasses

- [ ] State `dataclass` benefits and the separate invariant responsibility.
- [ ] Run the chapter example and core tests.
- [ ] Explain tuple ownership versus a caller-owned mutable list.

### Chapter 04 — Iterators and generators

- [ ] State lazy iteration, exhaustion, and streaming memory behavior.
- [ ] Run the chapter example and language-feature tests.
- [ ] Compare generator batching with materializing all input.

### Chapter 05 — Decorators and context managers

- [ ] Explain wrappers, `functools.wraps`, cleanup, and `finally` behavior.
- [ ] Run the chapter example and language-feature tests.
- [ ] Identify leaked state if a context manager does not restore it.

### Chapter 06 — Typing and protocols

- [ ] State structural typing, generics, and runtime-validation boundary.
- [ ] Run the chapter example and core tests.
- [ ] Explain why a repository protocol supports a fake/storage swap.

### Chapter 07 — Asyncio and concurrency

- [ ] Explain coroutine lifecycle, independent task composition, and event-loop blocking.
- [ ] Run the chapter example and language-feature tests.
- [ ] Compare serial await with `gather`; state cancellation follow-up.

### Chapter 08 — Logging and testing

- [ ] State contract/invariant/failure-path test purpose and secret-safe logging rule.
- [ ] Run the chapter example and all pytest suites.
- [ ] Identify why a dependency override prevents API test leakage.

### Chapter 09 — SQLite persistence

- [ ] Explain transaction scope and parameterized SQL boundary.
- [ ] Run the chapter example and SQLite tests.
- [ ] Demonstrate why string interpolation is not safe query construction.

### Chapter 10 — FastAPI

- [ ] Explain request validation, response contract, dependency injection, 422, and 404.
- [ ] Run the in-process example and API tests.
- [ ] State why a request-supplied user ID is not authorization.

## Advanced written modules

These are detailed offline guides, not new runnable chapter packs. Check each micro-topic after you can give contract, model answer, one trade-off, one failure mode, and one test or validation approach without searching.

### Module 01 — Execution and object model

- [ ] Import lifecycle, module cache, and import-side-effect risk.
- [ ] Name binding, mutation aliases, shallow/deep ownership.
- [ ] Defaults, closures, and late binding.
- [ ] Attribute lookup, descriptors, class versus instance state.
- [ ] Equality/hash stability and identity versus value semantics.
- [ ] Resource ownership, cycles, finalization, and explicit cleanup.

### Module 02 — Data structures, I/O, and security

- [ ] Choose list/tuple/dict/set/deque/heap/generator from operations and ownership.
- [ ] Explain expected complexity versus measured latency.
- [ ] State text/bytes/encoding boundary.
- [ ] Design file write/path/cleanup behavior.
- [ ] Reject unsafe deserialization and constrained archive/input handling.
- [ ] Redact secrets and control diagnostic exposure.

### Module 03 — Asyncio, threads, and processes

- [ ] Cooperative task scheduling and blocking-work diagnosis.
- [ ] Structured concurrency, cancellation, cleanup, and exception policy.
- [ ] Deadline, retry, and backpressure budget.
- [ ] Threads, lock scope, and GIL limitations.
- [ ] Processes, serialization, idempotency, and worker failure.
- [ ] Context/correlation propagation across boundaries.

### Module 04 — PostgreSQL, SQLAlchemy, and migrations

- [ ] Transaction invariant, isolation, constraints, and retry boundary.
- [ ] Request/job-scoped session or unit-of-work ownership.
- [ ] Query shape, N+1 detection, pagination, and `EXPLAIN` question.
- [ ] Pool budget and connection lifecycle.
- [ ] Expand–migrate–contract migration plan.
- [ ] Locking/version/idempotency decision for a concurrent write.

### Module 05 — Production FastAPI, security, and contracts

- [ ] HTTP/application/infrastructure separation.
- [ ] Response/error/version/pagination contract.
- [ ] Authentication, resource/tenant authorization, and audit decision.
- [ ] Structural, semantic, body-size, and rate validation layers.
- [ ] Idempotency/durable background-work model.
- [ ] CORS/proxy/secret/dependency policy from threat model.

### Module 06 — Testing, type checking, and observability

- [ ] Unit/integration/API/e2e evidence boundary.
- [ ] Fixture scope, fakes, mocks, and reset semantics.
- [ ] Async cancellation/race test without sleep-based proof.
- [ ] Static types versus runtime validation.
- [ ] Structured log, metric, trace, privacy, and cardinality plan.
- [ ] Declared/reproducible quality-gate rollout.

### Module 07 — Packaging, performance, and delivery

- [ ] Read current build/runtime/dev contract in `pyproject.toml`.
- [ ] Typed config, source precedence, validation, and secret handling.
- [ ] Measured profiling plan before optimization.
- [ ] CPU/memory/I/O diagnosis and appropriate execution model.
- [ ] Container health/least privilege/termination design.
- [ ] Compatible staged release with rollback or forward-fix plan.

### Module 08 — Senior scenarios

- [ ] Diagnose slow async integration with evidence and bounded remediation.
- [ ] Design idempotent state-changing API behavior.
- [ ] Plan a no-downtime large-table migration.
- [ ] Close a tenant-isolation authorization flaw.
- [ ] Bound task-list memory/query/pool behavior.
- [ ] Design duplicate-safe notification work.
- [ ] Run an incident investigation with safe observability.
- [ ] State local container evidence versus target-environment evidence.

## Explicit non-runnable lab boundaries

These checkboxes are for design readiness only. Do not mark them as proof that the repository ran the lab.

- [ ] Explain a PostgreSQL/SQLAlchemy/Alembic lab setup and what dependencies/service it needs.
- [ ] Explain a database migration rehearsal and target-environment lock/rollback evidence.
- [ ] Explain an auth/rate-limit deployment with an identity provider and shared state store.
- [ ] Explain a container/cloud deployment with IAM, networking, secrets, readiness, and failover tests.
- [ ] Explain a production load/telemetry experiment with representative data and SLOs.

## Graduation checks

- [ ] Complete a 45-minute mock: one Python object-model question, one async/persistence/API design, and one failure/rollout follow-up.
- [ ] For every answer, state a contract, trade-off, failure mode, test/metric, and limitation.
- [ ] Run the current local verification script after any code change; keep documentation-only claims separate from executable evidence.
