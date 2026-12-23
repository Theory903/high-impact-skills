---
name: high-impact-backend
description: "Implement or debug API, database, migration and asynchronous worker behavior. Use for FastAPI, SQLAlchemy, PostgreSQL, Pydantic, tenant RBAC, Redis, Celery, RabbitMQ, transactional consistency, retries and integration failures. Not for choosing the architecture (use high-impact-system-design); local branch cleanup (use high-impact-control-flow)."
---

# High-Impact Backend

## First decision
Start with the failed operation and the durable change it promises. For an external integration distinguish a rejected request, an unknown outcome and a confirmed failure before choosing a retry. See [Tenant boundaries and duplicate effects](references/decision-guide.md) for edge cases and worked examples.

Trace route/consumer → validated input → tenant and object scope → domain rule → query/transaction → side effects → output/client. Find the authoritative invariant. Use the existing framework, types, layers and domain nomenclature, not generic layers for their own sake. If available, consult high-impact-coding shared guides bpi-api.md, bpi-data.md, bpi-distributed.md and end-to-end-engineering.md.

## Implementation gates

- Boundary contracts: preserve request/response/error schema, optional and nullable semantics, legacy aliases, permissions, expected statuses and compatibility. Validate data at trust boundaries; reject invalid state in its owner. Keep typed domain values and intentional error mapping.
- RBAC and tenancy: enforce identity, scope, tenant and object access on every applicable path including list before pagination, mutation by ID, async jobs, integrations and cached reads. Test multiple roles, actual vs display persona, membership, ownership, denied/cross-tenant and trusted paths. Never collapse intentionally different policies for DRY.
- Persistence: use scoped queries, parameterized SQL, bounded pages and batch reads; inspect actual query volume/plans where relevant. Establish uniqueness, constraints, atomicity, transaction owner, appropriate locking and transaction retry behavior. Preserve ORM change tracking, avoid N+1 and accidental unbounded reads. Plan compatibility, rollout and data backfill for required schema evolution; do not rewrite applied migrations.
- Workflow: express explicit valid transitions and canonical business rules. Guard before effects, preserve ordering and idempotency. Use explicit typed commands / transition policies only when useful. Avoid duplicated status flags and contradictory state.
- External/async: define deadlines/timeouts, bounded concurrency, cancellation and cleanup. Use safe retry policy with idempotency, transactional outbox or reconciliation only when justified by failure model. Preserve queue acknowledgement ordering and durable effects. Never hide errors with broad catches or fake success.
- Operability: use established structured logger, safe correlation IDs, useful failure context and metrics; never leak secrets or tenant payloads. Reuse existing infrastructure.

## Verification

Reproduce real failure before fixing when feasible. Test success and negative paths, object access, state transitions, duplicate/concurrent operations, rollback and actual persistence/effects where applicable. Run focused and affected integration checks against real dependencies if available; distinguish simulated unit coverage from real integrations. Change actual feature wiring across route/schema/model/service/consumer as necessary and remove obsolete paths. Document blockers and exact final-state tests. Keep unrelated public contracts and user changes intact; do not deploy or publish without authorization.
