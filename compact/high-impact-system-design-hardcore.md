---
name: high-impact-system-design-hardcore
source: ../skills/high-impact-system-design-hardcore/SKILL.md
---
# high-impact-system-design-hardcore (compact)
>NOTE Full prose wins. Shared: reasoning-protocol, output-formats. Deepens high-impact-system-design; not replacement for sketches.
USE: capacity estimation, consistency, partitioning/hot keys, replication/failover, queues/backpressure, caching/invalidation, rate limiting, multi-tenancy, idempotency, cost/request, failure modes, design doc+alternatives+rollout/rollback. Real scale/reliability/cost, trade-offs quantified.
NOT: first-pass sketch -> high-impact-system-design; building service -> high-impact-backend; scaling existing backend incrementally -> high-impact-backend-scaling; algorithmic depth -> high-impact-hardcore-coding.
LIM: scope=quantified design/review; shard/data-model/consistency commit, paid infra, prod load-test, weakening guarantees, live migration -> G/APPR.
PF: [ ] load/correctness/budget BEFORE boxes EXPECT expected/peak traffic, data volume/growth, latency p50/p99, availability, 1 unbreakable invariant
    [ ] IF numbers fit 1 well-run database EXPECT say so, STOP
RULES:
1. Capacity: QPS avg/peak read/write; storage=size x count x retention x replication; bandwidth=payload x QPS; inputs measured|sourced|assumed. State breaks-first at 10x.
2. Consistency/data-type: strong=invariants (balances/uniqueness/permissions); eventual=staleness tolerable (feeds/counters/indexes). Read-your-writes where needed; name staleness bound.
3. Partition by access pattern: shard key=dominant query. Hot-key (celebrity tenant|viral item|time-ordered writes)+mitigation (salting|splitting|caching|isolation). Cross-shard queries/transactions: handled how|banned.
4. Replication/failover explicit: sync vs async=latency vs data loss. RPO, RTO, promotion trigger, split-brain prevention (fencing|quorum|leases), failover test. Untested=hypothesis, say so.
5. Queues decouple, don't create capacity: bounded, lag alarms, dead-letter, ordering|absence, pre-decided load-shedding (reject|degrade|sample).
6. Cache layers named (CDN|app|DB buffer|client), TTL+invalidation trigger; cache-aside|write-through|write-behind/type + stale window. Stampede plan (locking|jitter|stale-while-revalidate)+cold start.
7. Rate-limit/isolate tenants: per-tenant/key limits, expensive-op quotas, noisy-neighbour isolation (compute|storage|pools). Isolation model shared|schema|db-per-tenant; prove no cross-tenant read/starve/bill.
8. Idempotent writes: idempotency key|naturally idempotent; retries/redelivery/timeouts never double-charge/send/book. Dedup storage retention+lookup. Exactly-once effects > delivery claims.
9. Price: cost/request + /tenant expected/peak (compute|storage|egress|tail). Alternatives same load/reliability; flag cheaper-until-threshold.
10. Failure modes enumerated: cascading, retry storms (backoff+jitter+budgets mandated), thundering herds, poison pills, clock skew, partial deploys, slow-not-down deps. Each: detection|blast radius|mitigation|degraded mode.
11. Design doc: context, goals/non-goals, estimates, design, alternatives+why lost, consistency/failure analysis, cost, rollout/rollback (migration, dual-write/backfill, flags, per-step verification, abort trigger).
12. Boring reversible first; exotic pays rent vs load/invariant. One-way doors (data model|shard key|public API)=review effort; two-way=decide fast.
!WARN Commit shard key/data model/consistency expensive-to-reverse once prod data exists -> G/APPR.
GATES G/APPR: provisioning paid infra|multi-region|load-test prod/third-party; accepting weakened correctness/isolation/retention; migrating live data|dual-writing|cutting over traffic.
CHK: [ ] estimates recomputed EXPECT units, peak-vs-avg, replication overhead checked
     [ ] 1 read+1 write traced EXPECT cache miss/redelivery/replica lag, invariants hold
     [ ] each component killed on paper EXPECT down/slow/hot-key/full-queue/failed-deploy, degraded mode named
     [ ] cost/request same load/alternative; rollback trigger tested
SUP: high-impact-system-design=sketch first; high-impact-backend=build approved design; high-impact-backend-scaling=existing backend ceiling; high-impact-hardcore-coding=hot-path algorithmic/concurrency; high-impact-security=tenancy/auth/isolation audit; high-impact-personas=staff-engineer attack.
OUT: Verdict design 1 line+load/invariant sized for; Estimates QPS/storage/bandwidth, assumptions labelled; Design components/data flow/shard key/consistency per type; Alternatives table cost+why lost; Failure modes mode|detection|blast radius|degraded mode; Cost per request/tenant expected+peak; Rollout/rollback steps/flags/abort trigger; Unknowns unmeasured+untested failover plain; Next smallest prototype|measurement de-risking.
