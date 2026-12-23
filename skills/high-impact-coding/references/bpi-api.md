# BPI — API, security and domain workflows

Diagnose at the authoritative server/domain boundary. Verify framework/library versions and the real provider contract. Reference [OWASP API Security Top 10](https://owasp.org/API-Security/editions/2023/en/0x11-t10/), [FastAPI documentation](https://fastapi.tiangolo.com/).

## AP — API and protocol

| ID | Problem / signal | Owning cause → pattern | Prove / avoid |
|---|---|---|---|
| AP-001 | Inconsistent validation/status across endpoints | Boundary rule scattered → schema validation and consistent error mapping | Malformed, invalid, unauthenticated and conflict cases |
| AP-002 | Response fields mismatch clients | Drift/duplicate schema → authoritative response model, schema/client generation where used | Real serialization and contract tests |
| AP-003 | 200 OK after failed operation | Success not tied to completion → explicit result/error; async accepted status with durable tracking when applicable | Inject failure, no false success |
| AP-004 | Pagination skips or repeats on writes | Nonstable ordering/snapshot → stable unique sort key, keyset cursor and stated consistency | Concurrent insert/delete, ties, filters and cursor validation |
| AP-005 | Huge payload / request memory | Unbounded parameters, body or result → limits, pagination/streaming, quotas | Over-limit input rejected; response memory bounded |
| AP-006 | Retry duplicates create/request | Client ambiguity after timeout → scoped idempotency key, payload fingerprint, durable result | Simultaneous/repeated request, conflicting reuse |
| AP-007 | Webhook replay/spoof or duplicate delivery | No authentic/unique event boundary → verify provider signature on required body, freshness if supported, dedup durable effects | Invalid signature, replay, duplicate, out-of-order, transaction failure |
| AP-008 | Downstream error leaks or wrong status | Raw dependency error passed through → map to domain-safe error, preserve cause in protected telemetry | Expected provider errors, timeout, no sensitive data exposed |
| AP-009 | Existing clients break on release | Breaking contract → compatible evolve/deprecate/version, migration when necessary | Old/new client integration and rolling deploy |
| AP-010 | Wrong freshness/response reuse | HTTP caching semantics misaligned → correct cache-control, validators, Vary and authorization rules | Authenticated responses never leak; stale/conditional requests |
| AP-011 | Uploads/downloads exhaust process | Buffered or unbounded files → stream, size/type/content validation, safe storage/auth | Oversize, partial transfer, cleanup and retrieval permission |
| AP-012 | Multiple providers introduce branching | Provider contract varies → adapter for external differences, strategy only for genuine variation | Provider-specific errors and equivalent normalized contract |

## SE — Security and tenancy

| ID | Problem / signal | Owning cause → pattern | Prove / avoid |
|---|---|---|---|
| SE-001 | Access object by another user/tenant ID (BOLA/IDOR) | Identity confused with authority → server object authorization and tenant-scoped data queries | Denied cross-account reads/writes, jobs/exports; UI hiding isn't auth |
| SE-002 | Admin/function/field permissions bypass (BFLA/BOPLA) | Missing action/property rules → deny by default, allowlisted fields, server-side policy | Negative role/field/mass-assignment cases |
| SE-003 | Forged/expired/revoked token accepted | Weak authentication contract → maintained auth SDK, verify issuer/audience/signature/expiry, appropriate revocation | Invalid/expired token, wrong audience/issuer |
| SE-004 | Injection in SQL, shell or templates | Untrusted data treated as program → parameterized queries, APIs avoiding shell, contextual escaping/allowlisting | Malicious input is rejected/treated as data |
| SE-005 | SSRF or unsafe external fetch | User-controlled destination → restricted destination policy, address/redirect validation and network egress restrictions | Test denied private/reserved targets, redirect and DNS behavior |
| SE-006 | Secrets or PII in logs/config/URLs | Sensitive values cross boundaries → secret store, cryptographic transport, redaction and access policy | Scan logs/config/test failures; rotate leaked credentials as needed |
| SE-007 | Resource abuse, costly endpoints | Missing per-actor/tenant budget → rate limit, concurrency/body/token bounds, authorizations | Burst and sustained limits; protect legitimate workloads |
| SE-008 | Tenant routing ambiguity / data mix | Untrusted tenant context or missing scope in jobs/cache → validated trusted context, fail-closed routing, scoped state | Cross-tenant negative cases throughout request/worker/cache/storage |
| SE-009 | CSRF or permissive CORS | Misunderstood browser trust/session model → appropriate anti-CSRF controls, cookie and origin policy | Cross-origin browser tests; CORS isn't authorization |
| SE-010 | Path traversal or unsafe deserialization | Trusting file paths/serialized objects → safe parsing, canonical containment, allowlist, no untrusted pickle | Reject paths outside scope; resource bounds |
| SE-011 | Account takeover/brute-force/OTP abuse | Weak flow/rate limits → established auth policy, expiring single-use tokens, attempt limits, secure storage | Expiry, replay, concurrency, enumeration, lockout behavior |
| SE-012 | Insecure dependency or undocumented API exposure | Supply-chain/inventory gaps → maintained locked dependencies, advisory review, API inventory, restricted debug surfaces | Dependency scans, public route inventory, safe rollout |

## DO — Domain workflows and invariants

| ID | Problem / signal | Owning cause → pattern | Prove / avoid |
|---|---|---|---|
| DO-001 | Invalid state transition / impossible combination | Rules spread across callers → explicit transition policy or state machine if warranted | Illegal transitions, terminal state, concurrent transition |
| DO-002 | Incorrect money, stock or entitlement totals | Wrong authoritative formula or non-atomic invariant → exact arithmetic, ledger/constraint/transaction where needed | Reconcile, boundary, concurrent update, rollback |
| DO-003 | Duplicate payment, notification or enrollment | Effect retried without identity → durable idempotent command and unique business key | Retries, competing workers, ambiguous downstream completion |
| DO-004 | Half-completed multi-step operation | Partial transaction/effects → local transaction; compensating workflow only across necessary boundaries | Simulate failure after each effect, recovery visibility |
| DO-005 | Same rule differs across endpoints | Duplicate business knowledge → canonical domain function/policy used by all callers | Table-driven rule tests plus endpoint integration |
| DO-006 | Wrong quota/limit under concurrency | Check then consume non-atomic → atomic reservation/counter or DB invariant | Concurrent claims at boundary, expiry and recovery |
| DO-007 | Lost audit history / edited records | Mutation lacks durable provenance → immutable events or transactionally recorded audit facts as required | Actor, tenant, action, state change and protection/access |
| DO-008 | Time-limited action executes twice/late | Ambiguous clock and ownership → persisted deadline, explicit timezone, idempotent scheduling/state | Expiry, retry, DST where calendar based |
| DO-009 | Event replay regresses business state | Arrival order assumed authoritative → versions/sequences, conditional transitions, dedup and reconciliation | Out-of-order and replayed events |
| DO-010 | Soft-deleted entity accessible or uniqueness fails | Lifecycle semantics implicit → canonical active/deleted rules and compatible uniqueness/authorization | Queries, associations, restore and duplicate behavior |
