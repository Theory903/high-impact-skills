---
name: high-impact-backend-scaling
source: ../skills/high-impact-backend-scaling/SKILL.md
---
# high-impact-backend-scaling (compact; full wins)
PURPOSE: scale working backend under load: FastAPI/Postgres pooling, queues/idempotency, Render autoscaling+caps, k6 own systems, observability, connection limits, rollback. USE: latency/throughput/connection-exhaustion/instance-limits; payment state survives browser/session death (reconciliation). NOT double-charge bug->high-impact-backend. Assumes API works.
NOT-FOR: API bugs/CRUD->high-impact-backend; architecture-from-scratch->high-impact-system-design; security hardening->high-impact-security.
SHARED: reasoning-protocol, output-formats, fast-cheap-routing gates (../shared/).
LIM: connections total < Postgres ceiling+headroom incl jobs/migrations/admin/deploys/background; load-test ONLY owned/authorised, never third parties.
PF: [ ] bottleneck measured: app CPU|DB|pool|slow downstream|platform cap EXPECT p50/p95/p99+error-rate+saturation CPU/mem/pool-wait/queue-depth under realistic load BEFORE scaling
    !CAUT scaling wrong layer buys cost !=headroom; more instances vs exhausted DB=faster failure.
1 connection maths: instances x workers x pool + jobs/migrations/admin < Postgres limit+headroom; pooler PgBouncer-style transaction pooling as instances grow; pool exhaustion=random timeouts, check pool-wait before blaming queries.
2 FastAPI: async endpoints never block event loop (sync DB/CPU-heavy/blocking I/O -> threads/processes/queue); workers/instance tune vs measured CPU/mem, !=folklore.
3 slow work off request path: queues email/file/webhooks/retryable; queued job+retryable mutating endpoint=>idempotency key|natural dedupe; retries never double-charge/send/create.
4 platform caps: Render-style confirm autoscaling limits/instance sizes/bandwidth/build-deploy/DB ceilings actual plan BEFORE promising headroom; autoscale hitting plan cap=billing/G/APPR decision, !=config tweak.
5 load-test owned/authorised ONLY: k6|equiv staging mirrors prod shape payloads/data-volume/traffic-mix, ramp+sustained+spike.
6 cache deliberate: hot/read-heavy/staleness-tolerant, explicit TTL+invalidation; measure hit rate.
7 self-protection: timeouts every downstream, bounded retries backoff+jitter, circuit breakers cascade-risk, rate-limit/backpressure graceful degrade !=collapse.
8 observability before optimisation: structured logs, metrics latency-percentiles/error-rate/pool-queue saturation, traces hot path; saturating layer UNK -> next change=instrumentation, !=instances.
9 rollback every scale change: prev config/image restorable minutes, migrations backward-compatible rollout, named trigger error-rate/p99/saturation.
GATES !WARN G/APPR explicit: raise instances/plan-tiers/autoscaling caps increasing spend; any prod DB limits change; load-test production even own; migrations|queue/consumer affecting client data|in-flight jobs. Approval names target env+new limits+expected cost.
CHK: [ ] same k6 scenario post-change vs baseline p95/p99/error/saturation, same data-shape+duration
     [ ] connection totals peak instances < DB ceiling incl deploys/background
     [ ] failure paths: kill instance, stall downstream, replay job EXPECT idempotency+backpressure hold
     [ ] prod metrics post-rollout vs pre-agreed rollback triggers; report actual cost change
SUP: high-impact-system-design-hardcore (capacity/consistency trade-offs); high-impact-backend (behaviour bug under load).
OUT: Bottleneck layer+evidence metrics-under-load | Baseline p50/p95/p99,error,saturation,instance/pool | Change scaled/tuned,new limits,cost delta | Connection maths instances x workers x pool vs ceiling | Load test k6 scenario/env before->after | Failure checks idempotency/timeouts/backpressure/instance-loss | Rollback how+metric triggers.
EX: month-end p95 triples, CPU calm -> saturation check: instances x workers x pool > DB ceiling; cap pools+pooler+queue reports, re-run same load test; BAD add instances, worsen exhaustion. OUT bottleneck|baseline|change/cost|connection-maths|before-after|rollback.
REEL-REFINED: **Browser session is not the transaction.** Money flows: server-side state machine, idempotency keys, callback independent of redirect, ledger reconciliation, async settlement notification. A dead session must not kill or double a transaction. | Production engineering — idempotency, reconciliation, evals, safety — is the defensible skill; demos are common.
SRC: SKILL.md Source map (PostgreSQL/PgBouncer/FastAPI/Render/k6 docs > Kleppmann/Nygard/Gregg/Beyer > Dean-Barroso); hierarchy shared/source-of-truth.md — verify live, cite in output.
