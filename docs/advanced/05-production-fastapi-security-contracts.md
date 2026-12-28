# Advanced Module 05: Production FastAPI, Security, and API Contracts

> **Status:** Written offline guide. [Chapter 10](../../chapters/10-fastapi/README.md) and its in-process tests are the runnable FastAPI foundation.
>
> **Version baseline:** This project declares FastAPI `>=0.115,<0.116`. Authentication providers, JWT libraries, rate-limit stores, cloud secret managers, and deployment middleware are not added by this guide.

## Module contract

Design an HTTP API whose public contract, authentication/authorization, validation, error behavior, resource limits, and observability remain clear under versioning and failure. Do not confuse framework validation with complete security.

## Bite-sized lessons

### 1. Keep HTTP, application, and infrastructure boundaries explicit

**Contract.** Endpoint code validates transport input, invokes an application operation, translates expected errors, and delegates infrastructure through dependencies/interfaces.

**Model answer.** “I keep request/response models at the HTTP boundary, domain rules in application code, and repositories/clients behind injected dependencies. That lets contract tests change transport setup without faking domain invariants.”

**Trade-offs.** More layers aid testability and swap infrastructure, but excessive pass-through abstractions hide behavior. Use a boundary where ownership/failure semantics change.

**Failure modes.** ORM objects as public response contract, business rules in route decorators, global mutable stores, and a dependency that opens network resources per item in a list.

**Offline practice.** Split `POST /tasks` into request validation, actor authorization, task creation, persistence, and response mapping. Name error types at each boundary.

### 2. API contracts need versioning, errors, and pagination

**Contract.** Clients receive stable response models, documented status codes, deterministic pagination/order, and an error body that is safe and actionable.

**Model answer.** “I treat OpenAPI as an aid, not the entire compatibility policy. I make response fields additive where possible, use opaque cursor pagination with a stable sort, and publish an error code/message/correlation ID without internal traces.”

**Trade-offs.** Offset pagination is simple but degrades and shifts under writes. Cursor pagination needs stable ordering and opaque cursor versioning. Strict models expose mistakes early but need an evolution policy.

**Failure modes.** Returning internal exception text, page cursor based only on timestamp with ties, silently changing nullable semantics, and accepting unknown fields without a decision.

**Offline practice.** Specify `GET /tasks` including filters, maximum page size, sort, cursor contents, response envelope, invalid cursor error, and consistency caveat under concurrent writes.

### 3. Authentication proves identity; authorization checks every action

**Contract.** Authentication establishes an actor. Authorization evaluates whether that actor can perform a specific action on a specific resource in the current tenant/context.

**Model answer.** “I never authorize from a user ID supplied in request JSON. I authenticate once at the ingress boundary, derive the actor from verified credentials, then enforce resource and tenant policy in the application operation.”

**Trade-offs.** Central policy helpers improve consistency. Fine-grained checks can require data access and caching strategy. Token claims reduce lookups but can become stale.

**Failure modes.** Insecure direct object reference, missing tenant filter, trusting unverified token payload, role-only check without resource ownership, and logging bearer credentials.

**Offline practice.** For `POST /tasks/{id}/complete`, state actor source, ownership/role rules, tenant query predicate, 404-versus-403 policy, and audit event fields.

### 4. Validation has depth, size, and semantic limits

**Contract.** Schema validation rejects malformed structure; business validation enforces cross-field/state rules; infrastructure enforces body, rate, and resource limits.

**Model answer.** “Typed request models are the first boundary. I add explicit maximums, canonicalization policy, domain checks after lookup, and rate/body limits before expensive work.”

**Trade-offs.** Strict validation gives predictable clients but can complicate evolution. Permissive ingestion may be needed for forward compatibility, then unknown fields must be retained/rejected deliberately.

**Failure modes.** Giant JSON body, regex DoS, enum/value mismatch after schema pass, validation after expensive database work, and assuming client-side validation protects the API.

**Offline practice.** Make a validation matrix for a file-import request: field shape, max size, content type, actor permission, duplicate key, parsing failure, and asynchronous scan status.

### 5. Idempotency, retries, and background work need durable state

**Contract.** A client retry of a state-changing request has defined behavior. Work that outlives request handling is represented durably with observable status.

**Model answer.** “For externally visible creation/payment-like operations, I accept an idempotency key scoped to actor and request fingerprint, persist the outcome atomically with the business change where possible, and return the same result for equivalent retries.”

**Trade-offs.** Synchronous completion is simple but holds request resources. Queued work improves resilience but requires status APIs, retry/DLQ policy, and duplicate-safe consumers.

**Failure modes.** Fire-and-forget `asyncio.create_task` tied to request process, retries that duplicate side effects, no TTL policy for idempotency records, and a success response before durable acceptance.

**Offline practice.** Design a report-generation endpoint with submit/status/download APIs. State accepted versus completed status, duplicate requests, retry, cancellation, and artifact expiry.

### 6. Security headers, CORS, secrets, and dependency supply chain are policies

**Contract.** Browser, proxy, secret, and package behavior are configured from a threat model and deployment context, not copied middleware snippets.

**Model answer.** “I define allowed origins and credentials deliberately, enforce transport/proxy expectations at deployment, load secrets from an approved environment/manager boundary, rotate them, and keep dependencies pinned and reviewed.”

**Trade-offs.** Broad CORS simplifies development but risks credential exposure. Short secret rotation limits blast radius but requires operational automation. Security headers vary with browser/frontend architecture.

**Failure modes.** `*` origin with credentials, trusting spoofable forwarded headers without trusted proxy configuration, secrets in repository/logs, disabled TLS verification, and unreviewed dependency upgrades.

**Offline practice.** Write a deployment checklist for a browser client, an internal service client, and a CLI client. Identify which CORS/CSRF/token assumptions differ.

## Local and production boundary

The in-process FastAPI tests prove request validation, dependency override, and documented current endpoints. They do not prove TLS termination, reverse-proxy trust, browser behavior, database authorization, rate limiting across instances, secret-manager rotation, or cloud-scale background work.

## Interview checkpoint

**Prompt:** “How would you secure and evolve this API?”

Start with clients and data sensitivity. Then state authentication, resource/tenant authorization, validation/limits, error and pagination contract, idempotency, audit/log redaction, rollout compatibility, and tests. Avoid claiming that a generated OpenAPI schema or a passing local test alone secures production.
