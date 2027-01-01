---
name: high-impact-system-design-hardcore
description: Hardcore system design — capacity estimation with stated assumptions, consistency models, partitioning and hot keys, replication and failover, queues and backpressure, caching and invalidation, rate limiting, multi-tenancy isolation, idempotency, cost per request, and failure-mode analysis, closed by a design doc with alternatives and rollout/rollback. Use when a system must be designed or reviewed under real scale, reliability, or cost constraints and the trade-offs must be quantified. Not for a first-pass architecture sketch, use high-impact-system-design; not for building the service itself, use high-impact-backend; not for scaling an existing backend incrementally, use high-impact-backend-scaling; not for algorithmic coding depth, use high-impact-hardcore-coding.
---

# High-Impact System Design — Hardcore

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) ·
[output-formats](../../shared/output-formats.md). Deepens high-impact-system-design; doesn't replace
it for sketches.

## First decision

Load, correctness, budget before boxes: expected/peak traffic, data volume/growth, latency
(p50/p99), availability, the one unbreakable invariant. Numbers fit one well-run database? Say so,
stop.

## Working rules

1. **Estimate capacity:** QPS (avg/peak, read/write), storage (size × count × retention ×
   replication), bandwidth (payload × QPS); inputs labelled measured/sourced/assumed. State what
   breaks first at 10x.
2. **Consistency per data type:** strong for invariants (balances/uniqueness/permissions), eventual
   where staleness tolerable (feeds/counters/indexes). Read-your-writes where needed; name the
   staleness bound.
3. **Partition by access pattern:** shard key from dominant query. Hot-key analysis (celebrity
   tenant/viral item/time-ordered writes) + mitigation (salting/splitting/caching/isolation).
   Cross-shard queries/transactions: handled how, or banned.
4. **Replication/failover explicit:** sync vs async = latency vs data loss. State RPO, RTO,
   promotion trigger, split-brain prevention (fencing/quorum/leases), failover test. Untested =
   hypothesis, say so.
5. **Queues decouple, don't create capacity.** Bounded queues, lag alarms, dead-letter, ordering (or
   absence), pre-decided load-shedding (reject/degrade/sample).
6. **Cache layers named** (CDN/app/DB buffer/client) with TTL + invalidation trigger;
   cache-aside/write-through/write-behind per type with stale window. Plan stampedes
   (locking/jitter/stale-while-revalidate) + cold start.
7. **Rate-limit/isolate tenants:** per-tenant/key limits, expensive-op quotas, noisy-neighbour
   isolation (compute/storage/pools). State isolation model (shared/schema/db-per-tenant); prove no
   cross-tenant read/starve/bill.
8. **Idempotent writes:** idempotency key or naturally idempotent; retries/redelivery/timeouts never
   double-charge/send/book. Dedup storage gets retention + lookup design. Exactly-once effects >
   delivery claims.
9. **Price it:** cost/request + /tenant at expected/peak (compute/storage/egress/tail). Alternatives
   compared at same load/reliability; flag cheaper-until-threshold.
10. **Failure modes enumerated:** cascading failure, retry storms (backoff+jitter+budgets mandated),
    thundering herds, poison pills, clock skew, partial deploys, slow-not-down dependencies. Each:
    detection, blast radius, mitigation, degraded mode.
11. **Design doc:** context, goals/non-goals, estimates, design, alternatives + why lost,
    consistency/failure analysis, cost, rollout/rollback (migration, dual-write/backfill, flags,
    per-step verification, abort trigger).
12. **Boring, reversible first;** exotic components pay rent vs load/invariant. One-way doors (data
    model/shard key/public API) get review effort; two-way decided fast.

## Gates — stop and get explicit approval

- Committing to a shard key, data model, or consistency model that is expensive to reverse
  once production data exists.
- Provisioning paid infrastructure, multi-region deployment, or load-testing against
  production or a third party's system.
- Accepting a design that weakens an existing correctness, isolation, or data-retention
  guarantee.
- Migrating live data, dual-writing, or cutting over traffic.

## Verification

- Estimates recomputed; units, peak-vs-average, replication overhead checked.
- One read + one write traced incl. cache miss, redelivery, replica lag; invariants hold.
- Each component killed on paper (down/slow/hot key/full queue/failed deploy); degraded mode named.
- Cost/request at same load per alternative; tested rollback trigger.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-system-design | A first-pass sketch must precede quantified design |
| high-impact-backend | The approved design now needs building |
| high-impact-backend-scaling | An existing backend is hitting its current ceiling |
| high-impact-hardcore-coding | A hot path needs algorithmic or concurrency depth |
| high-impact-security | Tenancy, auth, or data-isolation claims need auditing |
| high-impact-personas | A staff-engineer archetype should attack the design |

## Output format

Default ([output-formats](../../shared/output-formats.md)):

```text
Verdict: design in one line, and the load/invariant it is sized for
Estimates: QPS, storage, bandwidth — assumptions labelled
Design: components, data flow, shard key, consistency per data type
Alternatives: options table with cost and why each lost
Failure modes: mode | detection | blast radius | degraded mode
Cost: per request / per tenant at expected and peak load
Rollout/rollback: migration steps, flags, abort trigger
Unknowns: unmeasured inputs and untested failover, named plainly
Next: smallest prototype or measurement that de-risks the design
```
