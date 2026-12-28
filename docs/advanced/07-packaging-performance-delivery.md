# Advanced Module 07: Packaging, Performance, and Delivery

> **Status:** Written offline guide. The existing package uses setuptools through [pyproject.toml](../../pyproject.toml), and its runnable verification is `./scripts/verify-all`.
>
> **Lab boundary:** No Dockerfile, container registry, Kubernetes manifest, CI workflow, cloud account, load test, or deployment configuration is included. Container/cloud exercises are not runnable locally from this repository.

## Module contract

Explain how Python code becomes a reproducible artifact, how performance work begins with measurement, and how delivery protects users through compatible configuration, health semantics, rollback, and observability.

## Bite-sized lessons

### 1. A package contract includes interpreter and dependency ranges

**Contract.** `pyproject.toml` declares build backend, package metadata, supported Python versions, and dependency constraints. A release must be reproducible from declared inputs.

**Model answer.** “I keep runtime and development dependencies explicit, set a supported Python floor, build in a clean environment, and test the installed artifact rather than relying only on source-path imports.”

**Trade-offs.** Broad version ranges reduce upgrade churn but allow more combinations. Tight pins improve repeatability but require deliberate security and compatibility updates. Libraries and applications may need different policies.

**Failure modes.** Undeclared transitive dependency, using editable install behavior as production evidence, Python-version drift, package data missing from a wheel, and credentials in build configuration.

**Offline practice.** Read the current `pyproject.toml`. State the current Python floor, build backend, runtime dependencies, and development dependencies. List what additional configuration a reproducible lock/build policy would require.

### 2. Configuration is an interface, not ambient global state

**Contract.** Configuration has typed fields, defaults only where safe, validation at startup, source precedence, secret handling, and a documented reload policy.

**Model answer.** “I parse configuration once at an explicit startup boundary, validate required values and ranges, avoid logging secrets, and pass typed settings into components rather than calling environment lookups throughout business logic.”

**Trade-offs.** Central settings increase transparency. Runtime reload adds flexibility but makes state/consistency harder. Environment variables are portable but need schema and deployment ownership.

**Failure modes.** Import-time environment reads, silent insecure defaults, secret values in error messages, environment-specific branches in core code, and configuration changes with no audit/version tag.

**Offline practice.** Define settings for API port, database URL, request timeout, feature flag, and secret key. Name validation, owner, safe log representation, and reload behavior for each.

### 3. Profile before optimizing

**Contract.** A performance claim names workload, metric, baseline, measurement method, confidence/repeatability, and changed bottleneck.

**Model answer.** “I reproduce the slow path with representative data, measure CPU/allocation/I/O wait using an appropriate profiler, make one hypothesis-driven change, then remeasure correctness and tail latency.”

**Trade-offs.** Streaming reduces memory but may add per-item overhead. Caching reduces origin load but introduces staleness and invalidation. Batching improves throughput but increases latency and blast radius.

**Failure modes.** Microbenchmarking empty code paths, optimizing an unmeasured function, using `time.time` for benchmark precision, ignoring warmup/GC, and assuming the GIL explains all latency.

**Offline practice.** For slow task-list serialization, make a profiling plan: representative cardinality, query count, serialization CPU, allocation, p50/p95, error rate, and a rollback metric.

### 4. Memory and CPU need different remedies

**Contract.** CPU-bound Python work, memory retention, allocation churn, and external wait require separate diagnosis and often separate execution models.

**Model answer.** “I use profiling to decide whether to improve algorithm/data shape, stream input, reduce object retention, batch I/O, move CPU work to processes/native libraries, or scale a bounded worker pool.”

**Trade-offs.** Process parallelism adds serialization and memory. Object pooling/caching can reduce allocation but increase lifetime bugs. Native code can improve speed but increases build/operational complexity.

**Failure modes.** Retaining request objects in global caches, unbounded queues, repeated string concatenation in hot paths, excessive JSON encode/decode, and scaling workers before fixing a database bottleneck.

**Offline practice.** Given increasing RSS with steady traffic, list evidence to distinguish a leak, cache growth, queue backlog, high-cardinality metrics, and allocator behavior.

### 5. Container and cloud delivery require separate evidence

**Contract.** A container artifact has a minimal runtime, non-root/user/file permissions policy, explicit configuration, health behavior, signal handling, resource limits, and vulnerability/update process. Cloud deployment adds IAM, network, managed services, autoscaling, and disaster recovery.

**Model answer.** “I build a reproducible artifact, run as least-privileged user, expose liveness/readiness that reflect dependencies appropriately, handle termination by stopping intake and draining within a deadline, and validate the deployment in its target environment.”

**Trade-offs.** Smaller images reduce attack surface but can complicate debugging. Readiness tied to every dependency prevents bad traffic but can turn a partial outage into total unavailability. Autoscaling may hide a hot partition rather than fix it.

**Failure modes.** Treating `localhost`/filesystem state as durable, running as root, baking secrets into images, liveness probe that restarts on a transient downstream error, and assuming a local container proves IAM/network/failover.

**Offline practice.** Design health endpoints for a service with a database and queue. State liveness, readiness, startup, termination, resource limits, secret injection, and what requires a real deployment test.

### 6. Delivery is a reversible decision sequence

**Contract.** A rollout has compatibility, migration, feature-flag, monitoring, rollback/forward-fix, and ownership decisions before traffic changes.

**Model answer.** “I ship additive compatible changes first, deploy behind a measured feature flag or staged traffic, watch user and system outcomes, and keep a rollback path that does not conflict with the data migration.”

**Trade-offs.** Canary rollout reduces blast radius but needs observability and operational complexity. Fast rollback is valuable but destructive schema changes may require a forward fix instead.

**Failure modes.** Database migration and breaking code in one release, flag default with no owner/expiry, no capacity test for rollout, rollback that reintroduces data incompatibility, and no runbook.

**Offline practice.** Plan a release that adds task labels and a filtered endpoint. Include schema/app sequence, flag, metrics, rollback condition, and cleanup date.

## Local lab status

Running `./scripts/verify-all` validates the current Python source, chapter examples, and pytest suite. It does not build or scan a container, benchmark representative production traffic, test a deployment, validate cloud IAM/networking, or establish capacity/SLO claims.

## Interview checkpoint

**Prompt:** “The service is slow and needs to ship tomorrow. What do you do?”

First protect users: identify regression, establish a rollback/flag option, measure the actual bottleneck, bound load, and communicate risk. Then make the smallest reversible change with monitoring. Do not promise a performance fix from an unmeasured cache, thread, or container change.
