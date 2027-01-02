---
name: high-impact-backend
source: ../skills/high-impact-backend/SKILL.md
---
# high-impact-backend (compact; full wins)
PURPOSE: APIs/services/data access/server logic implement+debug: endpoints, domain rules, tenant RBAC, persistence, migrations, workers, integrations FastAPI/SQLAlchemy/Postgres/Pydantic/Redis/Celery-style; incl double-charge trace working service.
NOT-FOR: load/pooling/queue throughput/idempotency-reconciliation design load+session-loss->high-impact-backend-scaling; DB->UI crossing->high-impact-coding lead; architecture boundaries->high-impact-system-design.
SHARED: reasoning-protocol, output-formats, anti-rework, fast-cheap-routing gates (../shared/).
LIM: 1 operation correctness here; behaviour under load/session-loss by design = scaling.
PF: [ ] operation + durable change promised rows/effects exactly-once for whom; external integration classify rejected|unknown-outcome|confirmed-failure BEFORE retry. "Random" failure = ordering|retry|missing constraint|tenant filter; raising line != wrong line.
TRACE: route/consumer->validated input->tenant/object scope->domain rule->query/transaction->side effects->output. Invariant once at owner: DB constraint > app checks, 1 transaction > compensation, existing table/job > new infra. Existing framework/types/layers/names, no generic layers.
CONTRACTS: schema/optional-vs-nullable/aliases/permissions/statuses/old-client compat preserved; validate trust boundary, reject invalid in owner; typed values, intentional errors; no fake success/broad catch/swallow.
RBAC/TENANCY !WARN identity/scope/tenant/object EVERY path list-before-pagination|mutation-by-ID|jobs|integrations|cached reads; test roles/persona/membership/ownership/cross-tenant-denied/trusted; different policies never collapsed DRY.
PERSISTENCE: scoped parameterised queries, bounded pages/batch, query volume/plans checked; uniqueness/constraints/atomicity/transaction-owner/locking/retry explicit; ORM tracking preserved, no N+1/unbounded; schema compat/rollout/backfill planned, applied migrations never rewritten. Threshold starting-point: unbounded list endpoint|per-row loop unbounded input = defect fix|explicit accept.
STATE: explicit transitions, 1 canonical rule statement, guard before effects, ordering preserved; no dup status flags/contradictory state; typed commands only earn place.
EXTERNAL/ASYNC !WARN timeouts/bounded concurrency/cancellation/cleanup per dependency; duplicate cases separate retry-in-call vs whole-op-again-later, both converge external+local = 1 call; provider idempotency key != stops 2nd local row. Outbox/reconciliation only failure-model justified (designing for load/session-loss=scaling; existing key/constraint fix 1 op=here). Ack AFTER durable effect.
OPS: structured logger/correlation/metrics boundaries; secrets/tenant payloads never logged; reuse infra first.
BAR: junior validated/access/status/success+failure test; senior duplicate/concurrent/crash-halfway/slow dep/old clients/large tenant; staff operation belong here, bad state impossible, rollout/observe/rollback/on-call.
FAIL: check-then-act race dup; retry double-effect timeout=failure assumption; tenant leak side path export/job/cache; partial commit rows vs effect unknown; unbounded read largest tenant.
EX: double charge healthy service no load spike: backend leads, trace 1 order logs/key/provider/rows/retries/double-submit; BAD frontend debounce+check-existing read, concurrent race; GOOD unique (order,intent)+stored key reuse+timeout=unknown query provider before re-charge+conflict returns original, tests concurrent/retry-timeout/rejected, refunds data-repair separate gated.
GATES !WARN G/APPR destructive migration|breaking contract|prod data repair/refunds|new external dependency|deploy. No fix claim w/o reproduce|stated impossible; no retry w/o rejected/unknown/confirmed.
CHK: [ ] success/negative/access/transitions/duplicate-concurrent/rollback/actual persistence; real integration vs simulated labelled
     [ ] wiring route/schema/model/service/consumer together, obsolete removed, unrelated intact
SUP: high-impact-backend-scaling (load/pooling/idempotency-reconciliation design); high-impact-control-flow (branch tangle); high-impact-system-design (size/new component); high-impact-quality (regression/release proof); high-impact-security (auth/secrets/exposure); high-impact-frontend-state (response cache/show impact).
OUT: operation+promised change -> trace evidence -> cause/design -> change by layer -> duplicate/failure cases -> tests -> gates/data-repair/risks.
SRC: SKILL.md Source map (PostgreSQL docs/RFC 9110/OpenAPI/OWASP ASVS/12factor > Kleppmann/Nygard/Hohpe-Woolf/Evans > Helland/Gilbert-Lynch); hierarchy shared/source-of-truth.md — verify live, cite in output.
TOP1: DB-constraint invariant + tenant-scoped queries + idempotency + duplicate/concurrent/rollback proof, vs average CRUD/try-catch/blind retry.
