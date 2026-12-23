# BPI — Databases, data engineering and caching

Inspect actual schema, workload, query plans, isolation, deployment and data ownership. Source anchors: [PostgreSQL query plans](https://www.postgresql.org/docs/current/using-explain.html), [transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html), [Redis docs](https://redis.io/docs/latest/), [SQLAlchemy](https://docs.sqlalchemy.org/). Use version-specific docs; no forced index/cache/migration.

## DB — Storage, SQL, integrity and ORM

| ID | Problem / signal | Owning cause → pattern | Prove / avoid |
|---|---|---|---|
| DB-001 | N+1 queries / slow list endpoint | Per-record I/O → set-based query, aggregate or ORM eager strategy suited to shape | Query count, duplicates, null relationships, tenant scope; avoid huge join cartesian product |
| DB-002 | High I/O/slow scans | Missing/selectivity-poor access path → inspect plan/stats, tune query, targeted composite/partial/covering index if justified | Representative plan/time/write overhead; don't add indexes blindly |
| DB-003 | Excess columns/large JSON transfers | Overfetching → projection, bounded pages, database aggregation, stream where suitable | Memory/network and required fields; preserve contracts |
| DB-004 | Pool exhausted/locked connection | Connections leaked, long-held transactions or excessive worker pools → scoped sessions, pool/timeouts sized to total DB capacity | Load, leak and error/cancel cleanup; don't raise pool arbitrarily |
| DB-005 | Lost updates / check-then-write race | Non-atomic read-modify-write → conditional UPDATE/atomic operation, versioned compare-and-swap or row lock as required | Independent real sessions, conflict outcome, invariant |
| DB-006 | Duplicate unique business record | Unenforced invariant → properly scoped UNIQUE constraint, atomic upsert/conflict handling | Concurrent inserts/duplicates; app-only exists check fails |
| DB-007 | Deadlocks or long lock wait | Inconsistent lock ordering, broad/long transactions → short transaction, consistent order, targeted locks, bounded whole-transaction retry when safe | Deadlock reproduction, rollback, safe retry |
| DB-008 | Phantom/write skew/incorrect cross-row invariant | Isolation inadequate → enforce constraint or use appropriate locking/serializable transaction with whole-transaction retry | Adversarial interleaving at actual isolation; no blanket isolation bump |
| DB-009 | Orphaned references / broken deletes | Weak relationships → FK/check/unique constraints, explicit delete lifecycle and cascade policy | Existing data validation, deletion and restore behavior |
| DB-010 | OFFSET pagination slows / inconsistent rows | Growing offset or unstable order → seek/keyset query with suitable ordered index when contract allows | Deep pages, ties, cursor integrity and concurrent changes |
| DB-011 | Replica read stale after write | Replication lag / incorrect consistency assumption → primary or causally consistent routing for required operations | Read-after-write and failover; document acceptable staleness |
| DB-012 | DB-per-tenant or RLS bypass | Routing/role/session state inappropriate → trusted tenant registry, fail-closed database selection, least privilege and safe pool scope; RLS where supported | Wrong tenant/session reuse, admin/owner bypass, background job routing |
| DB-013 | Migration locks or breaking rolling deploy | Schema changes incompatible/large synchronous backfill → expand/backfill/validate/switch/contract as appropriate | Realistic volume, old+new app versions and rollback/recovery |
| DB-014 | Incorrect aggregates across joins | Fanout multiplies rows → aggregate at correct grain then join; avoid unjustified DISTINCT as patch | Multi-child/no-child cases, exact totals |
| DB-015 | Bloated DB/WAL slow writes | Redundant indexes/churn/retention/payload mismatch → inspect writes, autovacuum/maintenance/storage policy and archive where needed | Measure write latency, bloat, restore and delete behavior |
| DB-016 | ORM lazy access after session close/async error | Loading lifecycle mismatched → explicit loading/projection in owning query; scoped unit of work | Real context/session close and async tests |
| DB-017 | Unbounded history/audit table | Missing retention/access strategy → retention policy, partition/archive only justified, preserve obligations | Old data retrieval/delete, storage and query plan |
| DB-018 | Many small per-row updates/inserts | Round-trip overhead → bulk operations or batched transactions with valid constraints and ORM semantics | Partial failure/conflict, triggers, generated IDs, chunk bounds |

## DA — Data pipeline, ingestion, search and durability

| ID | Problem / signal | Owning cause → pattern | Prove / avoid |
|---|---|---|---|
| DA-001 | Input schema drift / malformed rows | Source contract evolves → versioned validators, quarantine invalid records, alert and lineage | Mixed valid/invalid, no silent truncation |
| DA-002 | Duplicate imported records | No canonical identity → stable natural/source key, dedup/upsert, explicit normalization | Replay same and modified input, collisions |
| DA-003 | Large import OOM/long request | Materialized load → bounded streaming/chunks, durable job when necessary | Peak memory, partial failure, restart from checkpoint |
| DA-004 | Incremental sync skips records | Unstable watermark or time ties → ordered cursor/source position with tie-breaker, overlap/dedup if necessary | Late arrivals, same timestamp, restart and deletion semantics |
| DA-005 | Incorrect timezone/unit/currency normalization | Ambiguous data dictionary → canonical typed fields with explicit units, source preserved | Boundary conversions, DST and precision |
| DA-006 | Counts across systems differ | Partial/late updates or definition mismatch → reconcile by canonical keys, data-quality checks and explicit remediation | Known discrepancies, lineage and repeatable replay |
| DA-007 | Search relevance or query cost poor | Wrong index/model/access pattern → explain exact/full-text/vector needs, indexed search with filters | Gold queries, ranking/recall/latency, tenant isolation |
| DA-008 | Export leaks or incomplete snapshot | Wrong authorization/snapshot or streaming lifecycle → scoped query, stable snapshot policy, secure artifact lifecycle | Permissions, rows/totals and partial export |
| DA-009 | CDC duplicates or misses deletes | Offsets or event semantics wrong → durable source positions, idempotent consumer, tombstones/reconciliation | Crash/resume, duplicate, out-of-order changes |
| DA-010 | Untraceable derived data | Missing provenance/version → store source IDs, extraction/version/time and transformation evidence | Reproduce sample and trace output |

## CA — Caching (Redis or other caches)

| ID | Problem / signal | Owning cause → pattern | Prove / avoid |
|---|---|---|---|
| CA-001 | Stale data after write | No coherent freshness policy → cache-aside with explicit invalidation/version/TTL; don't cache critical data without consistency design | Write/update/delete and concurrent miss; specify stale bound |
| CA-002 | Cache stampede / thundering herd | Many concurrent misses → bounded single-flight per key, jitter or stale-while-revalidate if safe | Cold/hot miss load, lock/refresh failure |
| CA-003 | Memory eviction/key explosion | Unbounded cardinality/payloads → TTL, capacity/eviction policy, bounded keys, avoid cache for one-offs | Hit ratio, memory, evictions, fallback load |
| CA-004 | Cache failure takes entire API down | Cache incorrectly authoritative → degrade within safe source-of-truth capacity, timeouts/bulkheads | Cache outage and DB capacity; fail closed for security state |
| CA-005 | Cross-tenant cached response | Incomplete keys or invalid auth scope → include tenant/identity/permission/version as required; avoid unsafe shared caching | Two tenants/users with same IDs, revocation and mutation |
| CA-006 | Redis lock expires before work completes | Lease confused with ownership → avoid lock when atomic DB rule suffices; fencing/conditional writes when necessary | Pause, expiry, stale owner and network partition |
| CA-007 | Counter/rate limit inconsistent | Non-atomic multi-command update → atomic store primitive/script/transaction with well-defined expiry | Parallel requests, limits, TTL and failure policy |
| CA-008 | Cache slows service / negative cache | Low reuse or stale absence → measure benefit, bounded negative TTL where appropriate, remove ineffective cache | Reuse hit ratio and missing→created transition |
