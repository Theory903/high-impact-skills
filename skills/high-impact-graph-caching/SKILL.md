---
name: high-impact-graph-caching
description: Design caches whose entries depend on each other — entity and relation nodes, dependency-edge invalidation, version stamps, verified semantic caching, stampede protection, and staleness metrics. Use when cached results derive from other entities, one write must invalidate many derived entries, LLM/embedding answers are reused by similarity, or someone proposes caching balances, permissions, or other unsafe-to-stale values (refuse or bound it here). Not for general scaling, connection pools, or load testing, use high-impact-backend-scaling; not for RAG retrieval quality or answer correctness, use high-impact-rag-evals.
---

# High-Impact Graph Caching

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md).

## Stance

A cache is a second copy of the truth with an expiry policy. Every entry needs an owner, a source of truth, a staleness budget, and a named invalidator — without one you have scheduled a "sometimes it shows the old value" bug. Prefer a smaller cache you can invalidate correctly over a larger one you hope expires in time.

## First decision: what is cacheable, and what does staleness cost?

Classify each candidate before choosing technology:

- **Read/write shape:** hot, read-heavy, expensive to recompute, and stable between writes is cacheable. Write-heavy or cheap-to-compute data usually is not; caching it adds invalidation work for nothing.
- **Staleness cost:** what happens if a reader sees the previous value for seconds, minutes, or an hour — a stale product photo, a wrong price, a revoked permission still honoured? Price the worst case, not the average. That price sets the TTL and invalidation mechanism, not convenience.
- **Consistency expectation:** read-your-writes, monotonic reads, or eventual consistency? State it per surface. A user who just edited their profile and sees the old one experiences a bug, whatever the architecture diagram says.
- **Blast radius:** how many entries derive from one entity? If one write fans out to thousands of derived entries, invalidation design is the project; the store choice is a detail.

## Graph-structured cache model

Model the cache as a directed graph, even if it lives in Redis keys:

- **Entity nodes:** one canonical entry per entity (`user:42`, `product:918`), holding the entity as read from the source of truth.
- **Relation nodes:** edges/collections (`user:42:orders`, `product:918:reviews:page:1`) — lists go stale via membership, ordering and counts even when items do not.
- **Derived nodes:** computed views — aggregates, rendered fragments, search documents, LLM summaries — each recording exactly which entity and relation nodes it was computed from.
- **Dependency edges:** derived → depends-on → source, stored explicitly (tag set, reverse index, or entry metadata). Unrecorded dependencies can only expire by TTL — say so; then TTL is the correctness mechanism.
- Keep payloads versioned and self-describing: schema version, source version or updated-at, computed-at, and dependency list travel with the value, so a reader can judge freshness without a second call.

## Dependency invalidation

- **Reverse-edge traversal:** on write, walk dependencies backwards from the changed entity to every derived entry that consumed it, and invalidate or mark those entries stale. Bound the walk (depth, fan-out cap) and queue overflow asynchronously rather than blocking the write on a graph traversal.
- **Version stamps:** monotonic version (or source updated-at) per entity; derived entries record versions consumed, mismatch on read = stale even if unexpired. Survives missed delete events.
- **Delete vs. refresh:** deleting is simpler and safer; refreshing in place risks writing a value computed from a half-updated graph. Delete on write, recompute on read, unless recompute is so expensive that stampede protection cannot cover it.
- **Ordering:** write the source of truth first, then invalidate. Invalidating first opens a window where a concurrent read repopulates the cache with the pre-write value and it then lives for a full TTL. Version stamps or a short tombstone TTL close the race where it matters.
- **Cycles:** dependency graphs for derived data should be acyclic. If two entries depend on each other, one is not derived — find the real source of truth and point both at it.

## Semantic cache with verification

Reusing an LLM answer for a *similar* prompt is approximate caching, and approximation needs a verifier:

- Embed the prompt, retrieve nearest neighbours, and reuse only above a similarity threshold chosen from labelled examples of your own traffic — paraphrases that should hit and near-misses that must not. A threshold copied from a blog post is untested for your data.
- **Verify before reuse:** check the cached answer still satisfies cheap deterministic constraints — same entity IDs, locale, date range, tool/model version, citations still resolve. Where feasible run a small verifier (rules first, a cheap model second) and fall through to full generation on any doubt.
- Key the semantic layer by everything that changes the answer: model and prompt version, tenant, language, personalisation inputs. A hit across tenants is a data leak, not a saving.
- **Never semantic-cache money or permissions.** Prices, balances, entitlements, eligibility, and access decisions are exact-match territory at most, and usually should not be cached at all.
- Log near-threshold hits for review; semantic false hits are silent quality failures, so sample and grade them like eval cases.

## TTL plus event invalidation

Events (writes, webhooks, CDC, pub/sub) invalidate known changes promptly; TTL backstops missed events, unknown dependencies and others' data. Set TTL from the staleness budget, add jitter against synchronised expiry, and record "TTL only" as an explicit per-type decision.

## Stampede protection

When a hot entry expires, many readers recompute at once — a cache stampede (thundering herd) that can take down the source the cache was protecting.

- **Request coalescing:** one caller recomputes under a lock or single-flight mechanism; the rest wait briefly or serve stale. Locks need expiry, so a crashed recompute cannot wedge the key.
- **Stale-while-revalidate:** serve the stale value while one caller refreshes in the background, within a hard staleness ceiling past which readers must wait or fail. Default for read-heavy, staleness-tolerant surfaces.
- **Jitter and early refresh:** randomise TTLs and refresh hot entries probabilistically before expiry, so expiry is a slope, not a cliff.
- Bound recompute concurrency per key and globally; protect the database with the same backpressure as live traffic, because a cold cache *is* live traffic.

## Negative caching

Cache "not found"/empty results too (shorter TTL than positives), distinguish "does not exist" from "lookup failed" (never cache errors as absence), and invalidate on entity creation.

## Metrics: hit rate is not enough

- **Hit rate** per entry type, not just globally — a high global rate can hide a useless cache on the expensive path.
- **Stale-hit rate:** fraction of hits served past their staleness budget or with a version mismatch. This is the quality metric; hit rate alone rewards serving wrong answers quickly.
- **Invalidation lag:** time from source write to dependent entries invalidated or version-mismatched. Watch the tail, not the mean.
- **Cost saved:** recomputes avoided × measured recompute cost (database load, LLM tokens, latency), minus cache infrastructure and invalidation traffic. If it is not positive, delete the cache.
- Stampede signals: recompute concurrency per key, lock wait time, and source load spikes aligned with expiry.

## Unsafe caching — do not cache, or cache with extreme care

- **Money:** balances, prices at checkout, payment state. Display prices may be cached briefly; the charged amount must be re-read from the source of truth at transaction time.
- **Permissions:** role checks, revocations, session validity. A cached "allowed" outlives the revocation that mattered. If cached at all, seconds-level TTL plus event invalidation on revocation.
- **Personal data:** per-user entries keyed without the user, shared CDN caches for authenticated responses, and semantic hits across users all leak. Key by principal, mark private, and audit.
- **Time-sensitive data:** availability, inventory counts, OTPs, one-time tokens, and anything whose value is its freshness.

## Redis and Postgres patterns

- **Key design:** `entity:{type}:{id}:v{schema}` for entities, `derived:{view}:{id}` for computed views, principal in the key whenever the value is principal-specific. Namespacing by environment and schema version makes bulk invalidation a prefix change instead of a scan.
- **Hashes and tags:** store entity fields in a Redis hash when partial reads are common; maintain tag sets (`tag:product:918` → member keys) as the reverse dependency index, and expire tag sets with their members so the index does not leak.
- **Postgres as cache:** a materialised view or cache table with `computed_at`, `source_version`, and a JSONB dependency list is often enough, and keeps invalidation transactional with the write. Reach for Redis when latency or fan-out actually demands it.
- **pgvector semantic layer, with caution:** embeddings in Postgres make semantic lookup easy to add and easy to get wrong — index recall is approximate, thresholds drift as the corpus grows, and tenant filtering must happen *inside* the query, not after it. Filter by tenant, model, and prompt version before ranking by distance, and re-check exact constraints on the winning row.

## Worked shape

A product page is a derived node over product, price, review and inventory nodes, each with its own staleness budget. Prefer fragment assembly (description survives a price change; only the price fragment invalidates) over one monolithic entry that evicts everything on any change. Fragment version stamps make disagreement (new price, old promotion) detectable; decide per surface whether to serve, revalidate, or fall back to source.

## Failure modes

- Missed invalidation event → stale until TTL; version stamps and the TTL backstop bound the damage.
- Invalidation storm: one write fans out to a huge derived set; cap, queue, and coalesce repeated invalidations of the same key.
- Cache outage or cold start: the source must survive full traffic or degrade gracefully; a load-bearing cache needs the same capacity planning as the database.
- Poisoned entry: a bad write cached everywhere. Keep a per-prefix purge path rehearsed before you need it.
- Clock skew between writers and readers corrupting TTL and version comparisons; prefer source-assigned versions over clocks.

## Verification

- **Invalidation tests:** write an entity, assert every dependent derived entry is gone or version-mismatched, including list and aggregate nodes — not just the entity key.
- **Stale-read tests:** simulate a missed invalidation event and assert reads recover within the staleness budget via version check or TTL.
- Race test: a concurrent read during write must not repopulate the pre-write value for a full TTL.
- Stampede test: expire a hot key under load; assert one recompute, bounded source load, and no error spike.
- Semantic-cache test set: paraphrases that must hit, near-misses that must miss, cross-tenant prompts that must never hit.
- Negative-cache test: create the entity after a cached miss and assert it becomes visible within budget.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-backend-scaling | Bottleneck is pools, instances, or load, not staleness |
| high-impact-rag-evals | Cached answers are wrong because retrieval is wrong |
| high-impact-security | Cache keys or shared entries may leak across principals |
| high-impact-system-design-hardcore | Consistency model itself is undecided |

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md). Official
first: RFC 9111 *HTTP Caching* (2022) — freshness, revalidation, and
shared-cache rules; RFC 5861 *HTTP Cache-Control Extensions for Stale
Content* (2010) — stale-while-revalidate and stale-if-error ceilings; Redis
documentation (redis.io/docs) — the expiry and eviction semantics actually
configured; PostgreSQL documentation (postgresql.org/docs) —
materialized-view refresh and locking for Postgres-as-cache. Books: Martin
Kleppmann, *Designing Data-Intensive Applications* (2017) — consistency and
replication models behind staleness choices; Michael T. Nygard, *Release
It!* (2018) — overload and failure containment when the cache stops
protecting the source. Papers: Rajesh Nishtala et al., "Scaling Memcache at
Facebook" (NSDI, 2013) — leases, delete-on-write, thundering herds; Nathan
Bronson et al., "TAO: Facebook's Distributed Data Store for the Social
Graph" (USENIX ATC, 2013) — object/association graph caching; Andrea
Vattani, Flavio Chierichetti & Keegan Lowenstein, "Optimal Probabilistic
Cache Stampede Prevention" (VLDB, 2015) — probabilistic early refresh; Bang Fu & Di Feng, "GPTCache: An Open-Source Semantic Cache for LLM Applications Enabling
Faster Answers and Cost Savings" (NLP-OSS, 2023) — semantic-cache
architecture and false-hit limits (vendor-authored: performance claims are
tier 4).

## Output format

```text
Cacheable?: entry types, staleness budget and cost of a stale read
Graph: entity / relation / derived nodes and dependency edges
Invalidation: reverse traversal, version stamps, TTL backstop, lag target
Semantic layer: threshold source, verification checks, hard exclusions
Stampede: coalescing, stale-while-revalidate ceiling, jitter
Unsafe: what is never cached and why
Metrics: hit rate, stale-hit rate, invalidation lag, cost saved
Verification: invalidation, stale-read, race, and stampede test results
```
