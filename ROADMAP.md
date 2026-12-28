# Python Roadmap

## Runnable foundation

The following material has chapter examples and current pytest coverage. It is the runnable scope of this repository.

- [x] Values, mutability, `Decimal`, and data model
- [x] Functions and error boundaries
- [x] Dataclasses and invariants
- [x] Iterators and generators
- [x] Decorators and context managers
- [x] Typing, generics, and protocols
- [x] Asyncio task composition
- [x] Logging and pytest
- [x] SQLite transactions and parameterized queries
- [x] FastAPI request/response validation and dependency injection

## Published advanced written curriculum

The following is detailed offline study coverage in [docs/advanced](docs/advanced/README.md). It is not a claim of new local implementations, services, dependencies, or production proof.

- [x] Python 3.12 execution, imports, object model, ownership, equality, and cleanup
- [x] Data-structure choice, streaming I/O, filesystem safety, serialization, and secrets/logging boundaries
- [x] Advanced asyncio cancellation/timeouts/backpressure, threads, processes, and context propagation
- [x] PostgreSQL transaction/pool/query reasoning, SQLAlchemy unit-of-work design, and Alembic-style migration planning
- [x] Production FastAPI API contracts, authentication/authorization, validation limits, idempotency, and security policy
- [x] Testing layers, static typing adoption, structured logging, metrics, traces, and quality-gate rollout
- [x] Packaging, configuration, measurement, containers, delivery, and reversible rollout reasoning
- [x] Senior scenarios covering latency, duplicates, migrations, tenancy, incident response, and local-versus-production evidence

## Deliberately non-runnable labs

- [ ] PostgreSQL, SQLAlchemy, Alembic, and database containers are not installed/configured.
- [ ] Identity providers, shared rate-limit stores, and secret managers are not installed/configured.
- [ ] Docker, Kubernetes, CI, cloud accounts, cloud credentials, and deployment configuration are not included.
- [ ] Metrics/tracing backends and representative production load tests are not included.

These items have detailed preparation guides, but no local simulation is presented as proof of cloud or production behavior.

## Future runnable implementation work

- [ ] Select one advanced topic with a narrow local contract before adding dependencies or a service.
- [ ] Add declared/pinned dependencies and a reproducible local setup before adding a runnable PostgreSQL/ORM/migration lab.
- [ ] Add unit, integration, and failure-path tests appropriate to the new boundary.
- [ ] Mark cloud/container/database material runnable only when its local prerequisites and tests actually exist.
- [ ] Keep target-environment claims separate from local test evidence.
