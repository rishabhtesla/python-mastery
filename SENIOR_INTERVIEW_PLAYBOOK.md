# Python Senior Interview Playbook

Use this with [Coverage Map](COVERAGE_MAP.md) and the [Advanced Modules](docs/advanced/README.md). It is an answer-practice guide. It does not change the repository's runnable scope.

## A reliable answer structure

### First 30 seconds

1. Restate the observed behavior and the public/domain contract that cannot break.
2. Ask for scale, data sensitivity, SLO, deployment topology, and failure tolerance if they affect the choice.
3. Name the likely state/boundary: event loop, transaction, process, HTTP request, cache, or package artifact.
4. Give the first measurement or invariant you would inspect before selecting a remedy.

### Two-minute implementation/design answer

1. State the chosen design and why a simpler alternative fails under the stated constraint.
2. Name the ownership/lifetime rule, transaction/atomicity boundary, or API invariant.
3. State time/resource impact and the bounded failure behavior.
4. Give normal, boundary, and failure-path tests.
5. Describe rollout, telemetry, and what a local test still cannot prove.

## Concise model answer cards

| Topic | Model answer points | Trade-offs | Failure modes to name | Material |
|---|---|---|---|---|
| Python execution | Imports execute top-level code once per module cache; names bind to objects; mutation follows aliases. Keep initialization explicit and resource cleanup deterministic. | Import-time fail-fast versus testability/lifecycle; copy versus shared ownership. | Circular imports, mutable defaults, global test leakage, relying on finalizers. | [Module 01](docs/advanced/01-execution-object-model.md) |
| Object model and types | Use immutable value objects for stable hash/equality; protocols describe narrow capability; runtime validates untrusted data. | Value versus identity semantics; property abstraction versus simple field. | Mutable hash keys, broad `Any`, `cast` used as validation, shared class state. | Chapters 01, 03, 06; Module 01/06 |
| Collections and streaming | Choose structure from required operations and semantics; stream bounded work rather than materialize unknown input. | List simplicity versus deque/heap/generator memory behavior. | `pop(0)`, set-order assumptions, shallow nested aliases, unbounded queue/list. | Chapter 04; [Module 02](docs/advanced/02-data-structures-io-security.md) |
| I/O and security | Decode/validate at trust boundaries, constrain sizes/paths, use data-only formats for untrusted input, redact secrets. | Strict validation versus compatibility; detailed logs versus exposure. | `pickle` on untrusted bytes, path traversal, parser bombs, secrets in logs. | Chapter 05/09; Module 02 |
| Asyncio | Use cooperative tasks for independent I/O; bound concurrency, give cancellation/timeout a parent scope, remove blocking work. | Parallel latency versus downstream load/failure complexity; sync simplicity versus async scale. | Blocking event loop, unbounded gather, swallowed cancellation, orphan tasks. | Chapter 07; [Module 03](docs/advanced/03-asyncio-threads-processes.md) |
| Threads and processes | Threads integrate blocking I/O but require shared-state synchronization. Processes isolate CPU work but add serialization and idempotency issues. | Shared memory versus isolation; thread/process pool overhead. | GIL myths, compound map races, unpicklable worker payload, inherited connections. | Module 03 |
| Database work | Keep transaction short, enforce invariant with constraints, inspect SQL/query plan, size pools from database capacity. | ORM convenience versus explicit SQL; isolation/locks versus concurrency/retry. | N+1, global session, network call in transaction, SQLite assumption for PostgreSQL. | Chapter 09; [Module 04](docs/advanced/04-postgresql-sqlalchemy-migrations.md) |
| Migrations | Expand, backfill in observed batches, switch compatible code, verify, then contract. | Temporary duplication versus downtime/destructive simplicity. | Long locks, blind autogeneration, irreversible mixed deploy, rollback without data plan. | Module 04 |
| FastAPI/API contract | Validate at HTTP boundary, keep app/domain logic separate, specify errors/pagination/versioning, dependencies make test seams. | Strict response model versus evolution; cursor versus offset. | ORM leaked as API, unstable sort cursor, internal trace response, global store. | Chapter 10; [Module 05](docs/advanced/05-production-fastapi-security-contracts.md) |
| Security/auth | Authentication establishes actor; authorization checks actor, resource, action, and tenant. Keep secrets/config explicit. | Central policy versus context-specific rules; claims versus fresh lookup. | User ID from body, missing tenant predicate, token/log leak, permissive CORS. | Module 05 |
| Testing and typing | Test invariant at the owning layer; use fakes/mocks purposefully; types expose design ambiguity but are not runtime security. | Fast isolated test versus realistic integration test; strictness adoption cost. | Sleep-based test, all-mock suite, leaking fixture, coverage vanity, `Any` spread. | Chapter 08; [Module 06](docs/advanced/06-testing-types-observability.md) |
| Observability | Logs explain events, metrics quantify user impact, traces connect latency. Correlate safely and limit cardinality. | Detail versus cost/privacy; sample rate versus rare-event visibility. | Tokens/PII logs, user-ID metric label, no deploy marker, success-only dashboard. | Module 06 |
| Packaging/delivery | Pin declared inputs appropriately, test installed artifact, measure before optimization, release incrementally with rollback/forward-fix plan. | Broad ranges versus reproducibility; canary complexity versus blast radius. | Source-only success, environment drift, unmeasured cache/thread fix, destructive rollback. | [Module 07](docs/advanced/07-packaging-performance-delivery.md) |
| Cloud/container claims | State artifact and health contract, then name IAM/network/scale/failover evidence needed in target environment. | Local reproducibility versus target realism. | Root container, baked secrets, `localhost` durability, local demo claimed as cloud proof. | Module 07/08 |

## High-value follow-up responses

### “Can you make this faster?”

Say what you will measure first: request phase timing, query count/plan, CPU/allocation profile, pool wait, downstream latency, queue depth, p95/p99, and error rate. Then choose the smallest reversible change. A cache, task, thread, or process is a trade-off, not a universal speed button.

### “Can you make it safe?”

Name the asset and attacker, then authentication, authorization, validation/limits, secret handling, logging/redaction, dependency/deployment controls, and audit/incident evidence. Framework type validation alone is not complete security.

### “Can you make it reliable?”

Define accepted, committed, attempted, and completed states. Add durable state, idempotency, retry/backoff/DLQ policy, deadlines, backpressure, observability, and recovery behavior. Do not promise exactly-once external effects without a durable protocol.

### “Can you deploy it?”

Describe compatible configuration/schema, artifact build, startup/readiness/liveness/termination, least privilege, staged rollout, metrics, ownership, rollback/forward-fix, and target-environment verification. Be explicit that this repository does not contain a cloud/container deployment lab.

## Eight-session revision route

1. **Object model:** Chapters 01–06 plus Module 01. Explain mutable defaults, imports, equality/hash, and cleanup.
2. **Data/security:** Chapter 04/05/09 plus Module 02. Design a safe file import and streaming report.
3. **Concurrency:** Chapter 07 plus Module 03. Diagnose a slow async endpoint and compare thread/process options.
4. **Persistence:** Chapter 09 plus Module 04. Explain a transaction invariant, N+1 fix, pool budget, and no-downtime migration.
5. **HTTP/security:** Chapter 10 plus Module 05. Design a tenant-safe paginated endpoint with idempotency.
6. **Evidence:** Chapter 08 plus Module 06. Make a test/typing/telemetry plan for an incident-prone change.
7. **Delivery:** Module 07. Explain packaging, a measured optimization, health semantics, and staged release.
8. **Senior mock:** Module 08. Pick two scenarios and include an honest local-versus-production limitation.

Track concrete progress in [PROGRESS.md](PROGRESS.md). If an answer omits a contract, trade-off, failure mode, or test, return to the linked guide before adding more topics.
