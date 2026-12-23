# Production quality: type safety, tests, observability, lifecycle

Use this with language-specific standards for new components, risky refactors, public APIs, integrations, and production reviews. Scale checks to risk; do not add infrastructure or boilerplate without a reason.

## 1. Runtime and dependency longevity

- Prefer the ecosystem's maintained LTS line where available or a stable release with sufficient support horizon. Confirm runtime, framework, database, driver, operating system and library compatibility in official lifecycle/release docs when choosing/raising baselines. Compare stability, remaining fixes, dependencies, security and migration cost. Avoid unsupported versions, pre-release APIs, abandoned dependencies and default use of vendor-private interfaces.
- For existing projects, respect the pinned support matrix and reproducible dependency strategy. Do not upgrade everything incidentally to implement a feature. If EOL or vulnerability blocks safe delivery, identify it, propose scoped upgrade with compatibility checks and rollback, and disclose any unresolved risk.
- For new projects, establish explicit runtime/minimum version, dependency constraints, reproducible resolution/lock, CI matrix appropriate to supported runtimes, and a periodic upgrade/security maintenance approach. Use the ecosystem's maintained tools; do not switch tooling without benefit. Patch security/stability updates through normal test and release gates.
- Keep backwards-compatible API/schema changes when possible. Use deprecation and staged migrations when needed; verify persisted data, canary/rollback feasibility and operational ownership. Preserve state compatibility across rolling releases where applicable. Do not rewrite history or perform unapproved destructive operations.

## 2. Type-safe design

- Prefer typed public signatures, domain models, errors, request/response schemas, event payloads and important internal return values. Make nullability, units, invariants, state transitions and side effects explicit. Avoid untyped catch-all maps for defined shapes.
- Narrow unknown or nullable inputs with runtime validation or genuine predicates before use. Types are not runtime validators or security policy. Validate authorization and trust boundaries independently.
- Choose simple concrete types first; use interfaces/protocols, generics, discriminated/tagged unions and value types only when they express necessary constraints. Do not hide complexity behind elaborate generic types or duplicate schema definitions.
- Prefer generated clients/types from a canonical schema when supported; test real serialization and round trips, especially IDs, dates/time zones, exact decimals, enums, missing fields and compatibility.
- Do not silence type errors using unchecked casts, `Any`/implicit any, non-null assertions, `type: ignore`, `@ts-ignore`, overly permissive schemas or changed checker flags. If an unsafe third-party boundary truly requires a conversion, isolate it, validate it, document it and test it.
- Enable strict compiler/type-checker settings on new projects; use existing settings on legacy projects and raise strictness deliberately in the affected scope without masking errors or rewriting unrelated code.

## 3. Testing and verification

- Reproduce defects with a regression test that would fail for the old behavior when feasible. Use test-first red/green/refactor for nontrivial changes. Test observed behavior and invariants, not private call counts unless the count itself is a performance contract.
- Prefer deterministic, independent tests with clear arrange/act/assert or equivalent, reusable focused fixtures, controlled time/randomness where needed, and table-driven/parameterized cases for repeated scenarios. Avoid magic sleeps and flaky uncontrolled network calls; verify concurrency with real synchronization and independent sessions.
- Choose checks proportionately: unit for pure logic and branching; real integration for DB constraints/transactions, caches, brokers, auth and serializers; contract tests for producer/consumer compatibility; end-to-end tests for important flows; property/invariant tests for complex algorithms; load/fault tests for bottlenecks and recovery. Mock only genuine external dependencies or isolated boundaries; do not treat mocks as proof of real integration.
- Cover relevant normal, edge, empty, invalid, boundary, permission denied, cross-tenant, cancellation/timeout, partial failure, retry/idempotency, race, timezone/precision and rollback cases. Capture regressions at the boundary where they occur.
- Run targeted tests, then applicable broader test suites, formatting, lint, static typing, build/import/package checks and security/dependency scans using project-configured tools. Keep production checks in CI where appropriate. No arbitrary coverage targets or fake assertions; prioritize changed behavior and critical paths. Never claim unrun checks passed or invent benchmark numbers.

## 4. Structured logging and observability

- Use the project's standard logging API, central configuration, appropriate formatters and environment-dependent severity. Emit structured logs for meaningful boundary events (request/job outcome, failures, important state changes). Include consistent event names, UTC timestamps from logging infrastructure, correlation/request/trace ID, operation or service, duration and safe identifiers when useful; don't duplicate framework access logs.
- Use DEBUG for useful diagnostic detail, INFO for meaningful successful lifecycle/business outcomes, WARNING for recoverable anomalies, ERROR for failures requiring attention, CRITICAL for severe inability to function. Log exceptions with stack context at the responsible boundary once; preserve the original error/causal chain. Do not log and rethrow at every layer or silently swallow failures. Do not use ERROR for expected business rejections if normal telemetry suffices.
- Use parameterized, structured fields rather than string concatenation or dumping objects. Never put secrets, raw tokens, auth headers, passwords, sensitive prompt/customer data, financial/health records or unapproved PII into logs. Sanitize untrusted values/control characters and restrict access/retention; never expose internals to API clients. Tenant identifiers/correlation IDs must comply with data policy.
- For Python use the established logger or `logging.getLogger(__name__)`, configure handlers/levels once at application entry, use parameterized messages and compatible structured extras. Add exception context using `logger.exception` in an exception handler only at the owning boundary; don't configure root logging from library functions. Use existing context propagation for async/workers.
- Sample or rate-limit noisy telemetry while preserving critical events and metrics; avoid logging inside high-volume loops. Use bounded queues/async exporters only where warranted, and avoid blocking the hot path. Resist installing a new logging stack when the existing tool serves the need.
- Use metric counters for volume/errors, histograms for latency, gauges for saturation/backlog; low-cardinality metric labels. Trace requests across I/O/queues when useful using supported instrumentation; propagate context without secrets. Distinguish debug logging from protected audit trails, which need durable event semantics and access control when required.

## 5. Security, reliability, and completion

- Keep least privilege, tenant isolation, validated input, parameterized queries, secrets management, encryption/access controls and explicit error semantics. Use existing logging/security policy and avoid private sensitive output.
- Bound resource usage, retries/deadlines, queues, concurrency and memory; preserve transaction integrity, cleanup, idempotency and recovery. Add health checks, alerts, backup/restore and safe deployment strategy when needed by the operational requirement, not for every helper.
- Ensure actual implementation, contracts, migration, tests and relevant telemetry are complete within scope. When blocked, list the unverified stage and specific proof still required. Avoid claiming production readiness from compile success or a mock.
