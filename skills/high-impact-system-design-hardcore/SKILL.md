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

## Failure modes in depth

| Mode | Early signal | Design counter-move |
|---|---|---|
| Hot partition | One shard/tenant/key takes disproportionate load; averages look fine | Per-key load distribution in estimates; salting/splitting/isolation; alarm on skew, not just total QPS |
| Retry amplification | Timeout -> client retry -> queue growth -> more timeouts | Backoff + jitter + retry budgets + idempotency keys; shed load before queues saturate |
| Cache stampede | Hot key expires; every request misses simultaneously | Locking/request coalescing, jittered TTL, stale-while-revalidate; cold-start plan |
| Slow-not-down dependency | p99 latency climbs, threads/connections exhaust, no clean error | Timeouts, bulkheads (separate pools), circuit breaking, degraded mode per dependency |
| Poison message | One malformed item redelivers forever, blocking ordering | Dead-letter after bounded attempts, quarantine + alert, replay tooling |
| Split-brain failover | Two primaries accept writes during partition/promotion | Fencing/quorum/leases; promotion criteria written; failover tested, not assumed |
| Clock skew | Ordering/expiry/lease logic breaks across nodes | Monotonic clocks for durations, logical ordering where it matters, skew bounds stated |
| Partial deploy | Old and new versions run mixed schemas/protocols | Backward-compatible changes first, expand-then-contract migrations, versioned payloads |
| Backfill self-DoS | Migration/backfill competes with production traffic | Rate-limited backfill, off-peak windows, abort trigger, progress checkpointing |
| Cost blowup at peak | Egress/expensive-op tenant dominates bill, not request count | Per-tenant quotas + cost attribution; price peak, not just average |

## Worked mini-example (illustrative arithmetic, assumptions labelled)

URL shortener, assumed: 100M redirects/day (~1,160 avg read QPS; assume peak 5x avg =
~5,800 read QPS), 1M new links/day (~12 write QPS avg). Record assumed 500 bytes incl.
indexes: 1M x 500B = 0.5 GB/day, ~180 GB/year before replication; x3 replication ~540
GB/year. Read:write ~100:1, so cache-first reads with the database as source of truth;
strong consistency needed only for slug uniqueness (write path), eventual acceptable for
click counters (batched increments, staleness bound named, e.g. minutes). Hot-key risk:
one viral link — CDN/cache absorbs it; origin sees coalesced misses. What breaks first at
10x: cache hit ratio and origin connection pool, not storage — so the design spends effort
on stampede protection and pool sizing, not sharding. Verdict shape: one well-run database
plus cache fits stated load; sharding now would be rent-free exoticism. Every number above
is an assumption to replace with measured traffic, not a benchmark.

## Checklist with pass/fail criteria

- [ ] Estimates show avg and peak separately, read vs write, units checked, replication
  overhead included. FAIL: single QPS number, no peak factor, storage without retention.
- [ ] Invariant named; consistency chosen per data type with staleness bound where eventual.
  FAIL: "eventually consistent" with no bound or no read-your-writes decision.
- [ ] Shard key justified by dominant query; hot-key case analysed. FAIL: shard key chosen
  by entity tidiness while dominant query cross-shards.
- [ ] RPO/RTO stated; promotion trigger + split-brain prevention named; failover test
  planned or explicitly untested. FAIL: "highly available" as an adjective.
- [ ] Queues bounded with lag alarm, dead-letter, load-shedding decision pre-made.
  FAIL: unbounded queue as shock absorber.
- [ ] Every cache layer: TTL, invalidation trigger, stale window, stampede + cold-start plan.
- [ ] Idempotency: retries/redelivery/timeout traced for money/send/book writes; dedup
  retention stated. FAIL: exactly-once claimed from delivery semantics alone.
- [ ] Cost per request/tenant at expected and peak; alternatives compared at same
  load/reliability. FAIL: cheapest option priced at average, rival at peak.
- [ ] Rollout/rollback: migration steps, flags, per-step verification, abort trigger.
  FAIL: rollback = "redeploy previous version" after irreversible data change.
- [ ] One read + one write traced end-to-end incl. cache miss, replica lag, redelivery.

## Thresholds — starting points, not benchmarks

Starting points to replace with measured limits (labelled starting points,
not benchmarks — tune from your own saturation/latency measurements):

- **Utilisation headroom:** size so forecast peak sits at roughly 50–70% of
  the scarcest resource's measured saturation point; alarm on sustained
  utilisation above ~70% (queueing delay grows nonlinearly near full
  utilisation — measure where your system bends and move the number).
- **Queue lag:** alarm when oldest-message age exceeds ~25% of the
  end-to-end latency/SLO budget for that flow (or, for batch flows with no
  latency budget, a starting ~5 minutes), and on per-key/per-tenant skew
  before user-visible latency moves.
- **Latency budget:** allocate the p99 budget across dependencies before
  building; a single dependency timeout starting point is no more than
  ~1/3 of the end-to-end p99 budget, so one slow dependency cannot consume
  the whole budget alone.
- **Retry budget:** retries capped at a starting ~10% of original request
  volume per dependency, with backoff + jitter; beyond that, shed load.
- **Replication lag:** alarm when lag exceeds the stated staleness bound for
  that data type (starting point where none is stated: ~5 seconds for
  read-your-writes paths), not when users report stale reads.
- **Failover/availability:** treat any untested failover as unavailable for
  planning until drilled. Availability/latency targets come from product
  need and cost, not copied nines: each extra nine is a budget decision,
  stated as one.

## Anti-patterns

- **Resume-driven architecture:** components chosen for novelty; each must pay rent vs
  load/invariant or be cut.
- **Average-load design:** sizing for mean QPS; peaks and hot keys are the design problem.
- **Distributed by default:** microservices/sharding before one database is shown insufficient.
- **Consistency hand-wave:** eventual everywhere, including balances/uniqueness/permissions.
- **Queue as capacity:** buffering work the system can never drain; lag becomes silent data age.
- **Untested resilience:** failover, rollback, and restore described but never exercised.

## Source map (verify live, cite in output)

Follow [source-of-truth](../../shared/source-of-truth.md): this system's
measured load/latency/failure data > vendor documentation for the actual
components (volatile — verify limits, consistency and failover behaviour
live, vendor incentive labelled) > books/papers below. Books: Martin
Kleppmann and Chris Riccomini, *Designing Data-Intensive Applications*,
2nd ed. (O'Reilly, 2026; 1st ed. Kleppmann, 2017) — replication,
partitioning, consistency models, transactions and stream processing
trade-offs; Betsy Beyer, Chris Jones, Jennifer Petoff and Niall Richard
Murphy (eds.), *Site Reliability Engineering: How Google Runs Production
Systems* (O'Reilly, 2016 — check current edition) — SLOs, error budgets,
load shedding and cascading-failure practice. Papers: Giuseppe DeCandia
et al., "Dynamo: Amazon's Highly Available Key-Value Store", *Proceedings
of the 21st ACM Symposium on Operating Systems Principles (SOSP)*, 2007 —
availability/consistency trade-off, consistent hashing, quorum reads/writes
in production; Diego Ongaro and John Ousterhout, "In Search of an
Understandable Consensus Algorithm", *2014 USENIX Annual Technical
Conference (USENIX ATC '14)* — Raft leader election, log replication and
safety behind strongly consistent replication; Jeffrey Dean and Luiz André
Barroso, "The Tail at Scale", *Communications of the ACM* 56(2), 2013,
pp. 74–80 — why p99/p999 latency, fan-out and hedged requests dominate at
scale. Papers establish mechanisms and measured trade-offs in their
setting; they never substitute for this system's own load test.

## Top 1% vs average

Average draws boxes, quotes average QPS and calls the design "highly
available"; top 1% sizes peak against the scarcest resource with labelled
assumptions, chooses consistency per data type against a named invariant,
prices cost per request at peak, and writes the failure table — detection,
blast radius, degraded mode — before the rollout plan. Average adds
sharding, queues and multi-region for resume value; top 1% proves one
well-run database insufficient before paying rent on any of them, and
treats untested failover as no failover.
