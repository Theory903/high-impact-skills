# BPI — Architecture, verification, operations and AI integration

Use patterns only if their prerequisites and trade-offs match. Prefer simplest existing construction; follow [production quality](production-quality.md) and [engineering decisions](engineering-decisions.md). Reference [Google SRE monitoring](https://sre.google/sre-book/monitoring-distributed-systems/) for operational signals.

## AR — Architecture, design and maintainability

| ID | Problem / signal | Preferred pattern when justified | Prove / avoid |
|---|---|---|---|
| AR-001 | God class/long mixed-responsibility function | Cohesive modules/functions; pure decisions separate from I/O | Independent rule tests, reduced coupling; not split by line count |
| AR-002 | Repeated same business rule in callers | Canonical domain function/policy (DRY) | All affected paths share invariant; no unrelated generic utils |
| AR-003 | Speculative interfaces/classes/layers | Inline trivial wrappers; concrete functions/classes, YAGNI | Fewer hops, same contract; preserve real boundary abstractions |
| AR-004 | Third-party dependency leaks across domain | Adapter/facade at actual boundary; dependency inversion for unstable dependency | Contract tests, explicit lifecycle; no forwarding-only layer |
| AR-005 | Growing conditional for interchangeable business behavior | Strategy or simple dispatch map when variance is real | Equivalent contract for strategies; simple branch is fine for few cases |
| AR-006 | Risky global mutable singleton | Explicit injection/scoped resource ownership; module singleton only for appropriate lifecycle | Tests/isolation/concurrency; no service locator as substitute |
| AR-007 | Complex runtime object construction | Factory or builder only when construction genuinely varies/has constraints | Valid/invalid construction, deterministic output |
| AR-008 | Behavior shared via fragile inheritance | Composition/delegation or meaningful protocol | Substitution tests and side-effect contracts |
| AR-009 | Same cross-cutting concern scattered | Decorator/middleware at correct boundary, preserving async/types and behavior | Errors/ordering/context; not a decorator for hidden business logic |
| AR-010 | Domain data access inconsistent | Repository/query function only where centralizes real persistence behavior; unit of work for transaction scope | Integration against actual store; avoid generic CRUD wrappers |
| AR-011 | Many transitions/complex workflow | Explicit state machine for lifecycle or orchestration only when needed | Allowed/forbidden transitions, cancellation/retries |
| AR-012 | Direct dependents need notifications | Observer/event only for genuine decoupling; use transactional outbox for required durable effects | Delivery/lifecycle/order; direct function simpler otherwise |
| AR-013 | Domain and external layers tangled | Ports/adapters or modular boundaries if external ownership/testability warrants | Test pure decisions and integration; don't create boilerplate every feature |
| AR-014 | Existing architecture cannot scale one domain | Measure isolation/throughput/ownership, modular boundary then cell/service only when justified | Independent deployment/recovery and total operational cost |
| AR-015 | Changes require many unrelated edits | Identify unstable coupling, align module/public contracts, remove stale parallel paths | Call graph/diff/contract checks; no unrelated rewrite |

## TE — Tests and evidence

| ID | Problem / signal | Preferred pattern | Prove / avoid |
|---|---|---|---|
| TE-001 | Bug repeats after fix | Minimal failing regression at owning boundary; red/green/refactor | Old behavior fails, new behavior passes; don't rewrite expectations to pass |
| TE-002 | Mocked tests pass but DB/API behavior fails | Real integration/contract checks of actual schemas, isolation and error semantics | Independent real DB sessions/provider sandbox or supplied contract; don't claim live tests if unavailable |
| TE-003 | Coverage high but behavior wrong | Invariant/behavior-driven assertions, boundary and negative tests | Meaningful failures and changed path proof; no arbitrary coverage score |
| TE-004 | Flaky tests due to time/random/async | Controlled clock/seed, deterministic fixtures, explicit synchronization | Repeated tests with order variation; no magic sleep/retry to mask defect |
| TE-005 | Slow suite / fixture cross contamination | Focused independent fixtures, transaction/reset strategy, selective integration tests | Parallel/order-independent execution; no global shared mutable state |
| TE-006 | Release breaks old clients | Contract and compatibility matrix, migration/rolling-version tests | Old/new consumer validation and rollback path |
| TE-007 | Race hidden by sequential tests | Real concurrent independent sessions/workers and barriers/fault cases | Invariant under contention; no process-local mock proof |
| TE-008 | Performance improvement unverified | Baseline/profile/representative load with comparable conditions | Latency percentiles, throughput, memory/cost; label theoretical vs measured |
| TE-009 | Pure algorithm edge cases endless | Property-based/invariant tests + known examples and bounds | Duplicates, empty/extreme/adversarial inputs; shrinking if tooling supports |
| TE-010 | Types/lint errors hidden | Existing strict toolchain, repair actual mismatch, scoped legacy changes | Run actual formatter/lint/type checks; don't suppress errors |
| TE-011 | Fake end-to-end success | Real entry→storage/worker/UI workflow and relevant failure/permission tests | Assert durable effect, actual response, not file existence |
| TE-012 | Unavailable dependency prevents testing | State exact blocker, run remaining local checks, document needed environment | No invented test results or production-ready claim |

## OP — Observability, deployment, lifecycle and operations

| ID | Problem / signal | Preferred pattern | Prove / avoid |
|---|---|---|---|
| OP-001 | Logs noisy or reveal secrets | Named structured logger, contextual safe fields, severity, redaction, once at owning boundary | Capture log output, sensitive-field negative tests |
| OP-002 | Cannot diagnose p99 errors/overload | Measure latency, traffic, errors, saturation; trace meaningful dependencies with low-cardinality metrics | Reproduce known fault, actionable observation/alert |
| OP-003 | Trace/job correlation missing | Propagate trace/request/job IDs across safe boundaries; avoid sensitive identifiers | End-to-end correlation across service and worker |
| OP-004 | Alerts overwhelm on-call | SLO-oriented symptom and error-budget alerts, severity/action/runbook | Simulated incidents, expected alert and recovery |
| OP-005 | Dependency/runtime out of support | Stable maintained lifecycle/LTS when available, scoped upgrades, compatibility/security reviews | Supported-version CI, dependency resolution, rollback |
| OP-006 | Build differs across environments | Version/lock/config drift → reproducible environment, explicit config validation and immutable artifacts | Clean build, staging/prod compatibility; no credentials in config |
| OP-007 | Deploy interrupts traffic or data migration | Readiness/draining, backward-compatible contracts and staged rollout | Rolling deploy with in-flight requests/jobs and schema compatibility |
| OP-008 | Cost spike / infrastructure waste | Workload budget, cost attribution, quotas and profile/measure expensive path | Cost per operation and limits before/after; no arbitrary overprovision |
| OP-009 | Backup exists but restore fails | Untested RPO/RTO → automate backups, isolated restore and recovery drill | Actual restore with integrity/permission validation |
| OP-010 | Healthy probe hides unavailable service | Separate liveness/readiness and meaningful dependency policies | Fail dependency, no restart storm; service availability measured |
| OP-011 | Incident fix temporary / repeated | Evidence-based incident timeline, containment then root-cause repair and regression | Recovery plus permanent follow-up owner/removal trigger |
| OP-012 | Config/secrets change breaks rollout | Typed startup config, least privilege, secret rotation/versioned compatibility | Missing/invalid config fails safely, rotation test |

## AI — AI/ML, RAG and automation workflows

| ID | Problem / signal | Preferred pattern | Prove / avoid |
|---|---|---|---|
| AI-001 | Token/latency cost unexpectedly high | Budget, context limits, bounded retries, task-appropriate routing and measured workload | Usage/cost per operation, maximum input and retry failure |
| AI-002 | Model returns invalid structured output | Typed schema with runtime validation, bounded corrective attempt if useful, explicit failure | Malformed, partial, unknown fields, output truncation; never fabricate success |
| AI-003 | Hallucinated unsupported facts | Grounding, provenance, retrieval quality, uncertainty and evaluation on representative tasks | Relevant evidence/answer alignment and abstention for missing facts |
| AI-004 | Prompt injection or cross-tenant tool/data exposure | Treat retrieved content as untrusted, enforce tool scopes, tenant authorization and policy outside model, least privilege | Adversarial documents, cross-tenant queries, denied tool calls |
| AI-005 | Agent repeats irreversible action | Idempotency, explicit approval/authorization for side effects, typed tool contracts, durable execution state | Retry, cancelled action, duplicate/tool failure |
| AI-006 | Retrieval gives stale/wrong chunks | Canonical document identity/version, index update/invalidation, tenant filters and retrieval eval | Update/delete, missing/ambiguous docs, recall and latency |
| AI-007 | Model change degrades output quality | Versioned prompts/model config, regression eval and canary with quality/cost thresholds | Fixed representative dataset, compare metrics, rollback |
| AI-008 | Ingestion model output silently corrupts records | Treat extraction as untrusted, verify schema/business invariants, preserve source evidence/quarantine | Duplicate/invalid extraction, reconciliation and human review when consequential |

## Pattern dictionary (reverse lookup)

Use an implementation pattern only when the problem demands it; GoF names below are vocabulary, not required layers.

| Pattern family | Match and preconditions | Related BPI |
|---|---|---|
| Factory method / abstract factory / builder / prototype | Genuine construction variation, related object families, staged construction or justified copying; prefer direct construction first | AR-007, PY-003 |
| Singleton | Only genuinely process-wide resource with documented lifetime; prefer explicit ownership/injection; not global mutable business state | AR-006, CO-006 |
| Adapter / facade / proxy | Translate a foreign interface, simplify an actual subsystem, or control access/resource use at a documented boundary | AR-004, AP-012, SE-007 |
| Bridge / composite / flyweight | Independent abstraction/implementation variation, genuine tree structure, shared immutable intrinsic state for measured memory issue | AR-005, AL-007, PY-013 |
| Decorator | Add a composable cross-cutting behavior without breaking callable contract | AR-009, PY-015 |
| Strategy / template method | Genuine algorithm variation or well-defined shared workflow; prefer composition/function dispatch over rigid inheritance | AR-005, AR-008 |
| Command / state / chain of responsibility | Typed request/operation, explicit state transitions or ordered independent handlers; avoid needless dispatch layers | DO-003, DO-001, AR-009 |
| Observer / mediator | Real participant notification or coordination; explicit ownership and delivery assumptions | AR-012, DS-004 |
| Iterator / visitor / interpreter | Streaming traversal, stable object variants with independent operations, or a genuine constrained grammar; prefer established language primitives/parsers | PY-004, AL-007, SE-004 |
| Memento | Valid snapshot/undo semantics with bounded state; don't copy secrets or live resources blindly | PY-003, DO-007 |
| Repository / unit of work / ports and adapters | Data access ownership, transaction boundary, foreign dependency isolation | AR-010, AR-013, DB-016 |
| Cache-aside / single-flight | Repeated expensive reads with freshness, fallback and scope defined | CA-001, CA-002, CA-005 |
| Outbox / idempotent consumer / saga | Durable handoff, duplicate delivery and genuine cross-boundary compensation | MQ-002, MQ-001, DS-004 |
| Retry/backoff / circuit breaker / bulkhead / backpressure | Transient faults vs sustained failures vs resource isolation vs load control | DS-001, DS-002, DS-003, MQ-007 |
| Optimistic concurrency / locking / atomic write | Concurrent invariant requires compare-and-swap, scoped locks or transactional mutation | DB-005, DB-008, DO-006 |
| Cell/shard/silo / strangler migration | Measured hot partition/isolation need or gradual replacement without breaking consumers | DS-006, DS-009, DS-012, DB-013 |
