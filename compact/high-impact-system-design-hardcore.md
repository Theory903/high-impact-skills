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
## FAIL-MODES
hot partition (averages fine, 1 shard|tenant|key overloaded) -> per-key distribution, salting|splitting|isolation, alarm skew not total QPS; retry amplification (timeout->retry->queue->timeout) -> backoff+jitter+budgets+idempotency, shed before saturation; cache stampede (hot key expires, all miss) -> coalescing|jittered TTL|stale-while-revalidate, cold-start plan; slow-not-down dep (p99 climbs, pools exhaust) -> timeouts|bulkheads|circuit-break|degraded mode/dep; poison message -> dead-letter bounded attempts+quarantine+replay; split-brain -> fencing|quorum|leases, promotion criteria, failover TESTED; clock skew -> monotonic durations, logical ordering, skew bounds; partial deploy -> backward-compatible first, expand-contract, versioned payloads; backfill self-DoS -> rate-limited, off-peak, abort trigger, checkpoints; peak cost blowup -> per-tenant quotas+attribution, price peak not average.
EX(illustrative, assumptions labelled): shortener assumed 100M redirects/day ~1160 avg read QPS, peak 5x ~5800; 1M links/day ~12 write QPS; record 500B -> 0.5GB/day ~180GB/yr, x3 repl ~540GB/yr. Read:write ~100:1 -> cache-first, DB source of truth; strong=slug uniqueness only, eventual=click counters staleness bound named; viral link=hot key absorbed CDN|cache coalesced misses; breaks-first@10x=hit ratio+pool, not storage -> spend on stampede+pools, NOT sharding. 1 DB+cache fits; numbers=assumptions to replace measured, not benchmark.
CHK+: [ ] estimates avg+peak, read vs write, units, replication EXPECT all shown; FAIL single QPS|no retention
     [ ] invariant+consistency/type EXPECT staleness bound+read-your-writes decided; FAIL unbounded "eventual"
     [ ] shard key=dominant query + hot-key analysed; FAIL tidy entity, dominant query cross-shards
     [ ] RPO|RTO|promotion|split-brain EXPECT named, failover tested|explicitly untested; FAIL "highly available" adjective
     [ ] queues bounded+lag alarm+dead-letter+shed pre-decided; FAIL unbounded shock absorber
     [ ] cache/layer EXPECT TTL|invalidation|stale window|stampede|cold-start; [ ] idempotency traced money|send|book + dedup retention; FAIL exactly-once from delivery claim
     [ ] cost/request|tenant expected+peak, alternatives same load; FAIL cheapest@avg vs rival@peak
     [ ] rollout|rollback EXPECT steps|flags|per-step verify|abort trigger; FAIL redeploy-old after irreversible data change
     [ ] 1 read+1 write traced cache-miss|replica-lag|redelivery
LIM-START(starting points, not benchmarks, tune measured): peak ~50–70% scarcest-resource saturation, alarm sustained >~70%; queue-lag alarm oldest-msg >~25% end-to-end latency/SLO budget (batch no-budget ~5min) + per-key skew BEFORE user latency; p99 budget allocated/deps, 1 dep timeout ≤~1/3 end-to-end p99 starting point; retry budget ≤~10% original volume/dep backoff+jitter then shed; replication-lag alarm >stated staleness bound (none stated ~5s read-your-writes); untested failover=unavailable planning until drilled; availability|latency targets product need+cost, extra nine=budget decision stated.
SRC: measured load/latency/failure > vendor docs actual components (volatile, verify limits/consistency/failover live) > books/papers; Kleppmann&Riccomini Designing Data-Intensive Applications 2e O'Reilly 2026 (1e Kleppmann 2017) replication/partitioning/consistency/transactions; Beyer/Jones/Petoff/Murphy eds Site Reliability Engineering O'Reilly 2016 (check current ed) SLO/error-budget/load-shed/cascading failure; DeCandia et al Dynamo SOSP 2007 availability-consistency/consistent-hashing/quorum; Ongaro&Ousterhout Raft USENIX ATC 2014 consensus/log replication; Dean&Barroso Tail at Scale CACM 56(2) 2013 74–80 p99/fan-out/hedging. Papers=mechanisms in their setting, !=own load test; shared/source-of-truth.md.
TOP1: peak sized scarcest resource labelled assumptions, consistency/data-type vs named invariant, cost/request@peak, failure table detection/blast/degraded BEFORE rollout, 1 DB proven insufficient before sharding/queues/multi-region rent, untested failover=no failover vs average boxes/avg-QPS/"highly available".
ANTI: resume-driven architecture (component pays rent vs load|invariant or cut); average-load design; distributed-by-default before 1 DB shown insufficient; consistency hand-wave eventual incl balances|uniqueness|permissions; queue-as-capacity (lag=silent data age); untested resilience failover|rollback|restore.
