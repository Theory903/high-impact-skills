---
name: high-impact-backend-scaling
description: Scale a working backend under load — FastAPI/Postgres connection pooling, queues and idempotency, Render autoscaling and its caps, k6 load tests on your own systems, observability, connection limits and rollback. Use when latency, throughput, connection exhaustion, or instance limits are the problem, and when payment/transaction state must survive browser or session death (reconciliation after session loss). Not for a double-charge bug in a working service, use high-impact-backend; Not for general API bugs or CRUD correctness, use high-impact-backend; not for choosing an architecture from scratch, use high-impact-system-design; not for security hardening, use high-impact-security.
---

# High-Impact Backend Scaling

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md). Assumes the API already works.

## First decision

Find the actual bottleneck before scaling anything: app CPU, database, connection pool, a slow downstream, or a platform cap. Measure p50/p95/ p99 latency, error rate, and saturation (CPU, memory, pool wait, queue depth) under realistic load. Scaling the wrong layer buys cost, not headroom — more instances against an exhausted database makes failure faster, not rarer.

## Working rules

1. **Do the connection maths.** Total connections = instances × workers × pool size, plus jobs, migrations, and admin access. Keep it under the Postgres limit with headroom; use a pooler (e.g. PgBouncer-style transaction pooling) when instance count grows. Pool exhaustion looks like random timeouts — check pool wait time before blaming queries.
2. **FastAPI specifics:** async endpoints must not block the event loop (sync DB calls, CPU-heavy work, blocking I/O); offload those to threads/processes or a queue. Tune workers per instance against measured CPU/memory, not folklore formulas.
3. **Move slow work off the request path.** Queues for email, file processing, webhooks, and anything retryable. Every queued job and every mutating endpoint that can be retried needs idempotency: an idempotency key or natural dedupe so retries never double-charge, double-send, or double-create.
4. **Know your platform caps.** On Render-style platforms, confirm autoscaling limits, instance sizes, bandwidth, build/deploy constraints, and database connection ceilings for the actual plan before promising headroom. Autoscaling that hits a plan cap is a billing/approval decision, not a config tweak.
5. **Load-test only systems you own or are authorised to test.** k6 (or equivalent) against staging that mirrors production shape: realistic payloads, data volume, and traffic mix, with ramp-up, sustained, and spike phases. Never load-test third parties.
6. **Cache deliberately.** Cache hot, read-heavy, staleness-tolerant data with explicit TTLs and invalidation; measure hit rate.
7. **Protect the system from itself:** timeouts on every downstream call, bounded retries with backoff and jitter, circuit breakers where a failing dependency can cascade, and rate limits / backpressure so overload degrades gracefully instead of collapsing.
8. **Observability before optimisation.** Structured logs, metrics (latency percentiles, error rate, pool/queue saturation), and traces on the hot path. If you cannot see which layer saturates first, the next change is instrumentation, not instances.
9. **Plan rollback with every scale change.** Previous config/image restorable in minutes, migrations backward-compatible during rollout, and a named trigger (error rate, p99, saturation) for reverting.

## Gates — stop and get explicit approval

- Raising instance counts, plan tiers, or autoscaling caps that increase spend; any change to production database limits.
- Running load tests against production, even your own.
- Migrations or queue/consumer changes that affect client data or in-flight jobs. Approval names the target environment, new limits, and expected cost.

## Verification

- Re-run the same k6 scenario after the change; compare p95/p99, error rate, and saturation against the baseline — same data shape, same duration.
- Confirm connection totals under peak instances stay under the database ceiling, including deploys and background jobs.
- Exercise failure paths: kill an instance, stall a downstream, replay a job — idempotency and backpressure must hold.
- Watch production metrics after rollout against the rollback triggers agreed beforehand; report actual cost change.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-system-design-hardcore | Capacity/consistency trade-offs |
| high-impact-backend | Behaviour bug under the load issue |

## Worked example (hypothetical)

Input: p95 latency triples at month-end and requests time out, though CPU looks calm. Decision: measure saturation first; connection maths shows instances × workers × pool exceeding the database ceiling, so cap pools, add a transaction pooler, queue report generation, and re-run the same load scenario before buying bigger instances. Bad: scale instances up and worsen pool exhaustion. Output shape: bottleneck with evidence, baseline percentiles, change and cost, connection maths, before/after load test, rollback trigger.

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md). Official first: PostgreSQL documentation (postgresql.org) — connection limits and server configuration for the actual version; PgBouncer documentation (pgbouncer.org) — pool modes and what transaction pooling breaks; FastAPI documentation — async/def concurrency behaviour and blocking risks; Render documentation (render.com/docs) — autoscaling, instance and database plan caps, verified live before promising headroom; Grafana k6 documentation (grafana.com) — load-test scenarios and pass/fail thresholds. Books: Martin Kleppmann, *Designing Data-Intensive Applications* (2017) — replication, partitioning and consistency costs under load; Michael T. Nygard, *Release It!* (2018) — timeouts, circuit breakers, bulkheads and backpressure; Brendan Gregg, *Systems Performance* (2nd ed., 2020) — saturation/utilisation method for finding the real bottleneck; Betsy Beyer et al. (eds.), *Site Reliability Engineering* (2016) — SLOs, overload handling and rollback discipline. Papers: Jeffrey Dean & Luiz André Barroso, "The Tail at Scale" (*Communications of the ACM*, 2013) — why p95/p99, not averages, set the scaling target.

## Output format

```text
Bottleneck: layer + evidence (metrics under load)
Baseline: p50/p95/p99, error rate, saturation, instance/pool counts
Change: exactly what was scaled/tuned, new limits, cost delta
Connection maths: instances × workers × pool vs database ceiling
Load test: k6 scenario, environment, before → after results
Failure checks: idempotency, timeouts, backpressure, instance loss
Rollback: how, and the metric triggers for using it
```

## Reel-refined rules: payment-grade state

- **Browser session is not the transaction.** Money flows: server-side state machine, idempotency keys, callback independent of redirect, ledger reconciliation, async settlement notification. A dead session must not kill or double a transaction.
- Production engineering — idempotency, reconciliation, evals, safety — is the defensible skill; demos are common.
