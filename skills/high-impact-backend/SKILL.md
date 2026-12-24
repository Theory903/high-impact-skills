---
name: high-impact-backend
description: "Implement or debug API, database, migration and asynchronous worker behavior. Use for FastAPI, SQLAlchemy, PostgreSQL, Pydantic, tenant RBAC, Redis, Celery, RabbitMQ, transactional consistency, retries and integration failures. Not for choosing the architecture (use high-impact-system-design); local branch cleanup (use high-impact-control-flow)."
---

# High-Impact Backend

## First decision
Start with the failed operation and the durable change it promises. For an external integration distinguish a rejected request, an unknown outcome and a confirmed failure before choosing a retry. See [Tenant boundaries and duplicate effects](references/decision-guide.md) for edge cases and worked examples.

## Think it through
Do this quietly before acting. Scale it to the task: seconds for a one-line fix, real effort for a costly or hard-to-reverse choice. Show the conclusion and its reason, not the steps.

1. **Real problem.** Work out what the person needs to be true when you finish, and why now. If the request is a proposed fix, check it against the cause.
2. **Evidence.** Look at the real route, query, stored rows, logs and callers before forming a view. Know which parts you saw and which you assume.
3. **Paths.** Consider different kinds of answer, including doing nothing, removing something or reusing what exists. For an obvious small task, skip this.
4. **Shortest complete path.** Take the one with the fewest moving parts that fully solves the problem, including its failure cases. Short never means dropping a check that protects people, money or data.
5. **Prove it.** Try to break your own answer, then check it against step 1. If the evidence disagrees, change the answer.

**What the request may hide:** A "random" failure is usually ordering, a retry, a missing constraint or a tenant filter. The line that raised is often not the line that is wrong.

**Shortest path here:** Enforce the rule once at its owner. Prefer a database constraint over application checks, one transaction over compensation code, and the existing table or job over new infrastructure.

Pass all three levels before you finish. Raise only what changes the result; do not widen the scope on your own.

- **Junior, is it right?** Input is validated, access is checked, the right status is returned, and a test covers success and failure.
- **Senior, will it hold?** What happens on a duplicate request, two at once, a crash halfway, a slow dependency, old clients and a large tenant?
- **Staff, is it the right thing?** Should this operation exist in this service? Can the bad state be made impossible? How is it rolled out, observed and rolled back, and who carries it on call?

## Bring in support
This skill leads and owns the result. Call a supporting skill only when its condition is true; most small tasks need none.

| Support | Call it when |
|---|---|
| `high-impact-control-flow` | The rule sits in tangled branches or states |
| `high-impact-system-design` | Load, data size or a new component drives the choice |
| `high-impact-quality` | The fix needs regression proof or a release check |
| `high-impact-frontend-state` | A response change affects what the UI caches or shows |

Load it by name with your skill tool, or read `../<skill-name>/SKILL.md`. Give it one specific question and what you already know, use its answer, then return here. If the main problem turns out to belong to it, say so and let it lead. A supporting skill does not call the lead back or start its own chain. If another installed skill fits a specific tool or file type better, use that; if a skill is missing, continue with the rules here.

## Working rules
Trace route/consumer → validated input → tenant and object scope → domain rule → query/transaction → side effects → output/client. Find the authoritative invariant. Use the existing framework, types, layers and domain nomenclature, not generic layers for their own sake. If available, consult high-impact-coding shared guides bpi-api.md, bpi-data.md, bpi-distributed.md and end-to-end-engineering.md.

## Implementation gates

- Boundary contracts: preserve request/response/error schema, optional and nullable semantics, legacy aliases, permissions, expected statuses and compatibility. Validate data at trust boundaries; reject invalid state in its owner. Keep typed domain values and intentional error mapping.
- RBAC and tenancy: enforce identity, scope, tenant and object access on every applicable path including list before pagination, mutation by ID, async jobs, integrations and cached reads. Test multiple roles, actual vs display persona, membership, ownership, denied/cross-tenant and trusted paths. Never collapse intentionally different policies for DRY.
- Persistence: use scoped queries, parameterized SQL, bounded pages and batch reads; inspect actual query volume/plans where relevant. Establish uniqueness, constraints, atomicity, transaction owner, appropriate locking and transaction retry behavior. Preserve ORM change tracking, avoid N+1 and accidental unbounded reads. Plan compatibility, rollout and data backfill for required schema evolution; do not rewrite applied migrations.
- Workflow: express explicit valid transitions and canonical business rules. Guard before effects, preserve ordering and idempotency. Use explicit typed commands / transition policies only when useful. Avoid duplicated status flags and contradictory state.
- External/async: define deadlines/timeouts, bounded concurrency, cancellation and cleanup. Use safe retry policy with idempotency, transactional outbox or reconciliation only when justified by failure model. Preserve queue acknowledgement ordering and durable effects. Check two separate cases: a retry inside one call, and the whole operation called again later. In both, the external effect and the local rows must end up the same as after one call; a provider's idempotency key does not stop a second local row. Never hide errors with broad catches or fake success.
- Operability: use established structured logger, safe correlation IDs, useful failure context and metrics; never leak secrets or tenant payloads. Reuse existing infrastructure.

## Verification

Reproduce real failure before fixing when feasible. Test success and negative paths, object access, state transitions, duplicate/concurrent operations, rollback and actual persistence/effects where applicable. Run focused and affected integration checks against real dependencies if available; distinguish simulated unit coverage from real integrations. Change actual feature wiring across route/schema/model/service/consumer as necessary and remove obsolete paths. Document blockers and exact final-state tests. Keep unrelated public contracts and user changes intact; do not deploy or publish without authorization.
