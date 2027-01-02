---
name: high-impact-backend
description: APIs, services, data access, and server-side logic — implement or debug endpoints, domain rules, tenant RBAC, persistence, routine migrations (not production schema migration under load/rollback risk — backend-scaling), async workers, and integrations (FastAPI, SQLAlchemy, PostgreSQL, Pydantic, Redis, Celery-style stacks). Use for API/service bugs including tracing a double charge in a working service, and for building server behaviour end to end. Not for load, pooling, queue throughput, or designing idempotency/reconciliation under load and session loss, use high-impact-backend-scaling; not for a change crossing database to UI, use high-impact-coding as lead; not for architecture boundaries, use high-impact-system-design.
---

# High-Impact Backend

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · [anti-rework](../../shared/anti-rework.md) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md). Neighbours: [backend-scaling](../high-impact-backend-scaling/SKILL.md) · [coding](../high-impact-coding/SKILL.md) · [system-design](../high-impact-system-design/SKILL.md) · [security](../high-impact-security/SKILL.md).

## First decision

Start with the failed or requested operation and the durable change it promises: what rows/effects must exist afterwards, exactly once, for whom. For an external integration, distinguish a rejected request, an unknown outcome, and a confirmed failure before choosing a retry — each has a different safe response. A "random" failure is usually ordering, a retry, a missing constraint, or a tenant filter; the line that raised is often not the line that is wrong. Boundary check: is this correctness of one operation (here) or behaviour under load/session loss by design ([backend-scaling](../high-impact-backend-scaling/SKILL.md))? A double charge in a working service is traced here; redesigning payment state to survive session death at volume is scaling.

## Working rules

### Trace the operation

Follow route/consumer → validated input → tenant and object scope → domain rule → query/transaction → side effects → output/client. Find the authoritative invariant and enforce it once at its owner: prefer a database constraint over application checks, one transaction over compensation code, the existing table or job over new infrastructure. Use the existing framework, types, layers, and domain names — no generic layers for their own sake.

### Boundary contracts

Preserve request/response/error schema, optional vs nullable semantics, legacy aliases, permissions, expected statuses, and compatibility for old clients. Validate at trust boundaries; reject invalid state in its owner. Typed domain values and intentional error mapping; no fabricated success, broad catches, or swallowed errors.

### RBAC and tenancy

Enforce identity, scope, tenant, and object access on every applicable path: list before pagination, mutation by ID, async jobs, integrations, cached reads. Test multiple roles, actual vs display persona, membership, ownership, denied/cross-tenant, and trusted paths. Never collapse intentionally different policies for DRY; similar-looking checks may be different rules.

### Persistence

Scoped, parameterised queries; bounded pages and batch reads; inspect actual query volume/plans where relevant. Establish uniqueness, constraints, atomicity, transaction owner, appropriate locking, and transaction-retry behaviour explicitly. Preserve ORM change tracking; no N+1 or accidental unbounded reads. Schema evolution plans compatibility, rollout, and backfill; never rewrite applied migrations. Starting-point threshold: any list endpoint without a bounded page size, or a loop issuing per-row queries over unbounded input, is a defect to fix or explicitly accept.

### Workflow and state

Explicit valid transitions and one canonical statement of each business rule. Guard before effects; preserve ordering. No duplicated status flags or contradictory state; derived state has one authoritative representation. Typed commands/transition policies only when they earn their place.

### External and async effects

Deadlines/timeouts, bounded concurrency, cancellation, and cleanup defined per dependency. Check two duplicate cases separately: a retry inside one call, and the whole operation called again later — in both, external effect plus local rows must end as after one call; a provider idempotency key does not stop a second local row. Safe retry, transactional outbox, or reconciliation only when justified by the failure model (designing that machinery for load/session-loss is backend-scaling; using an existing key/constraint to fix one operation is here). Preserve queue acknowledgement ordering and durable effects: ack after the effect is durable, not before.

### Operability

Established structured logger, safe correlation IDs, useful failure context, metrics at operation boundaries. Never leak secrets or tenant payloads into logs. Reuse existing infrastructure before adding any.

### The three-level bar

- **Junior, is it right?** Input validated, access checked, right status returned, test covers success and failure.
- **Senior, will it hold?** Duplicate request, two at once, crash halfway, slow dependency, old clients, a large tenant.
- **Staff, is it the right thing?** Should this operation exist in this service? Can the bad state be made impossible? Rollout, observability, rollback, who carries it on call?

### Failure modes

- **Check-then-act race:** uniqueness checked in code, duplicates slip in concurrently. Counter: DB constraint as the authority; handle the conflict error as a normal outcome.
- **Retry double-effect:** timeout treated as failure, retry charges/sends/creates twice; or provider key reused while a second local row is written. Counter: classify rejected/unknown/confirmed; make local write and external effect converge to one.
- **Tenant leak via side path:** main route scoped, but export/job/cache/list-before-pagination path is not. Counter: enumerate every path to the data; test cross-tenant denial on each.
- **Partial commit:** rows written, side effect failed (or reverse), no record of which. Counter: one transaction where possible; otherwise explicit state + reconciliation path, stated.
- **Unbounded read:** list/report loads a whole tenant table; fine in dev, fatal on the largest tenant. Counter: bounded pages/batches, query plan checked at realistic volume.

## Worked example

Input: "Some customers are charged twice for one checkout. Service otherwise healthy, no load spike."
Decision: correctness bug in a working service → backend leads (scaling only if the fix becomes designing reconciliation under session loss at volume). Trace one double-charged order end to end: request logs, idempotency key handling, provider records, local payment rows, retry paths, double-submit from client.
Bad: add a frontend debounce and a "check existing payment" read before charging; concurrent retries still race past the check.
Good: evidence shows client retry after timeout creates a second payment row with a new key. Fix at the owner: unique constraint on (order, payment intent), reuse the stored key on retry, classify provider timeout as unknown-outcome and query provider state before re-charging, conflict returns the original payment. Regression tests: concurrent duplicate, retry-after-timeout, provider-rejected. Existing double charges listed for refund — data repair separated from code fix, approval-gated.
Output shape: trace evidence → root cause → fix by layer (constraint/service/contract) → duplicate-case tests → affected-records plan → residual risk.

## Gates

- Approval before: destructive/irreversible migration, breaking API contract change, data repair/refunds on production records, new external dependency, deploying.
- No fix claimed without reproducing the failure or stating why reproduction is impossible; no retry added without the rejected/unknown/confirmed classification.

## Verification

- Success and negative paths, object access, state transitions, duplicate/concurrent operations, rollback, actual persistence/effects. Real-dependency integration where available; simulated unit coverage labelled as such.
- Feature wiring changed across route/schema/model/service/consumer together; obsolete paths removed; unrelated contracts and user changes intact.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-backend-scaling | Load, pooling, queues, or idempotency/reconciliation design is the question |
| high-impact-control-flow | The rule sits in tangled branches or states |
| high-impact-system-design | Data size, load, or a new component drives the choice |
| high-impact-quality | The fix needs regression proof or a release check |
| high-impact-security | Auth model, secrets, or exposure surface changes |
| high-impact-frontend-state | A response change affects what the UI caches or shows |

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md). Official first: PostgreSQL documentation (postgresql.org/docs) — constraints, transactions, locking, EXPLAIN for the actual query; RFC 9110 (HTTP Semantics) — method/status/idempotency meaning; OpenAPI Specification (spec.openapis.org) — the published contract; OWASP Application Security Verification Standard (asvs.owasp.org) — auth/access-control verification; 12factor.net — config/process/deploy shape. Books: Martin Kleppmann, *Designing Data-Intensive Applications* (2017) — consistency, replication, transaction trade-offs; Michael T. Nygard, *Release It!* (2018) — timeouts, circuit breakers, failure containment; Gregor Hohpe & Bobby Woolf, *Enterprise Integration Patterns* (2003) — messaging/outbox vocabulary; Eric Evans, *Domain-Driven Design* (2003) — aggregate/bounded-context ownership. Papers: Pat Helland, "Life beyond Distributed Transactions" (CIDR, 2007) — idempotent messaging over global transactions; Seth Gilbert & Nancy Lynch, "Brewer's Conjecture…" (*ACM SIGACT News*, 2002) — what partitions force you to give up.

## Top 1% vs average

Average ships CRUD with try/catch, trusts the client, and retries blindly. Top 1% puts the invariant in a DB constraint inside one transaction, scopes every query by tenant/owner, makes duplicates safe with an idempotency key, and tests duplicate/concurrent/rollback paths against real persistence. External effects go through an outbox or equivalent (Hohpe & Woolf; Helland), never a hopeful second write.

## Output format

Operation and promised durable change, trace evidence, root cause or design, change by layer, duplicate/failure cases handled, tests run, gates pending, data-repair needs, residual risks.
