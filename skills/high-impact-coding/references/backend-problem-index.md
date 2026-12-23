# BPI 0000 — Backend Problem Index

A PEP-inspired, searchable directory of high-impact Python and backend engineering problem patterns. BPI IDs are local stable identifiers, not official Python PEPs, OWASP IDs, severity ratings, or empirical prevalence rankings. This catalog covers recurring failure classes and design decisions; it is intentionally extensible, not an exhaustive list of all possible defects.

## Index protocol

Each category page provides stable IDs, symptom/recognition clue, likely underlying failure, suitable pattern or native remedy, and verification. The entries are engineering hypotheses: confirm evidence, inputs, versions, workload, authorization, ownership, and constraints first. Prefer existing language/framework primitives and the smallest correct change. Test the pattern's failure cases, not just its happy path. Cite IDs when triaging complex issues, not in application code.

Classify impact for the actual system: **P0** ongoing security exposure, irreversible data loss, critical integrity or availability failure; **P1** significant broken behavior, recurring reliability issue or breached service objective; **P2** bounded correctness/performance/maintainability problem; **P3** low-risk ergonomic improvement. These are suggested triage labels, not universal priorities. Urgent containment is not a substitute for permanent repair.

Operational sequence: identify symptom → reproduce with evidence → trace owner/invariant → locate IDs → choose pattern by prerequisites/trade-offs → make minimal complete change → verify → remove obsolete path. Report uncertain diagnosis explicitly. Do not apply every entry to each task.

## Category directory

195 entries in 16 categories in this edition. The separate [CF 0000 conditional-refactoring index](conditional-refactoring.md) provides 32 concrete branch-reduction pattern selectors that supplement these problem categories (not counted in the BPI total).

| Category and ID range (count) | Read | Typical search terms |
|---|---|---|
| PY — Python language/semantics (PY-001–PY-016; 16) | [Python, typing and DSA](bpi-python.md) | mutable default, closure, aliasing, iterator, import, exception, resource, time, decimal |
| TY — Type system and contracts (TY-001–TY-010; 10) | [Python, typing and DSA](bpi-python.md) | Any, optional, wrong type, protocol, cast, schema, overload, generic |
| AL — Algorithm/data structure (AL-001–AL-016; 16) | [Python, typing and DSA](bpi-python.md) | nested loops, top k, search, graph, range, dedup, complexity, memory |
| AP — API/protocol contracts (AP-001–AP-012; 12) | [API, security and workflows](bpi-api.md) | HTTP status, OpenAPI, cursor, payload, version, timeout, webhook |
| SE — Security and tenancy (SE-001–SE-012; 12) | [API, security and workflows](bpi-api.md) | BOLA, auth, injection, SSRF, token, cache leak, tenant, secrets |
| DO — Domain/workflow invariants (DO-001–DO-010; 10) | [API, security and workflows](bpi-api.md) | state machine, money, inventory, duplicate, permissions, audit, side effect |
| DB — Relational storage/query (DB-001–DB-018; 18) | [Database and data](bpi-data.md) | N+1, index, explain, deadlock, transaction, isolation, pool, migration |
| DA — Data/ingestion/search (DA-001–DA-010; 10) | [Database and data](bpi-data.md) | schema drift, export, reconciliation, batch, lineage, search, CDC |
| CA — Cache/state acceleration (CA-001–CA-008; 8) | [Database and data](bpi-data.md) | cache-aside, stale, TTL, stampede, Redis, eviction |
| CO — Concurrency/runtime (CO-001–CO-012; 12) | [Concurrency and distribution](bpi-distributed.md) | async, blocking, race, cancellation, semaphore, process, memory |
| MQ — Queues/events/workers (MQ-001–MQ-012; 12) | [Concurrency and distribution](bpi-distributed.md) | Celery, RabbitMQ, acknowledgment, outbox, poison, replay, lease |
| DS — Distributed reliability/scaling (DS-001–DS-012; 12) | [Concurrency and distribution](bpi-distributed.md) | retry, circuit breaker, bulkhead, partition, cell, failover, replication |
| AR — Architecture/design (AR-001–AR-015; 15) | [Architecture, quality and operations](bpi-quality.md) | layers, coupling, strategy, adapter, factory, decorator, repository |
| TE — Testing/verification (TE-001–TE-012; 12) | [Architecture, quality and operations](bpi-quality.md) | flaky, mock, regression, property, load, contract, test isolation |
| OP — Operations/lifecycle (OP-001–OP-012; 12) | [Architecture, quality and operations](bpi-quality.md) | logs, metrics, trace, incident, EOL, CI, health, DR, cost |
| AI — AI/ML/automation integration (AI-001–AI-008; 8) | [Architecture, quality and operations](bpi-quality.md) | hallucination, structured output, prompt injection, token, RAG, provenance |

## Symptom-to-ID shortcuts

| Observed symptom | Candidate IDs to inspect |
|---|---|
| Data leaks across tenants | SE-001, SE-002, SE-008, DB-012, CA-005, DS-006, AI-004 |
| Duplicate payment, email or job | DO-003, AP-007, MQ-001, MQ-002, MQ-004 |
| Inventory or balances corrupted | DO-002, DB-005, DB-006, DB-008 |
| API p95/p99 high or DB overloaded | DB-001, DB-002, DB-004, CO-001, DS-005, OP-002 |
| Slow Python memory-heavy loop | AL-001, AL-005, AL-008, PY-013, CO-008 |
| Only production failures after upgrade | PY-010, TY-008, AP-009, OP-005, OP-006 |
| Async warnings or hung requests | CO-001, CO-002, CO-003, CO-004, CO-005 |
| Stale or inconsistent responses | CA-001, CA-002, DB-011, DS-007, AP-010 |
| Broken pagination / duplicated records | AP-004, DB-010, DA-004 |
| Invalid result presented as success | PY-007, TY-003, AP-003, AI-002, TE-001 |
| Repeated worker crashes or lost events | MQ-002, MQ-003, MQ-004, MQ-005, MQ-006, MQ-007 |
| Lots of wrappers / hard-to-change code | AR-001, AR-002, AR-003, AR-004, AR-005 |
| Nested if/else, repetitive updates, RBAC branching, lifecycle checks | CF-001–CF-032 in [conditional refactoring](conditional-refactoring.md); PY-006, DO-001, DO-005, AR-005, AR-011 |
| Test suite green but actual flow broken | TE-002, TE-003, TE-006, TE-007 |
| Model cost spike, unsafe response | AI-001, AI-002, AI-003, AI-004, OP-008 |

## Maintenance rules

Assign IDs once; never reuse or renumber them. Add a new entry only for a distinct violation/decision and include aliases, evidence, eligible solution, anti-pattern or contraindication, and a verification criterion. Mark obsolete guidance superseded and link the replacement. Avoid duplicating general principles or dated API specifics; link official current sources and check the deployed version. Cross-reference related IDs. Counters and categories are design choices, not claims of completeness or frequency.

## Source starting points

Use official version-specific docs rather than treating this catalog as a specification: [Python](https://docs.python.org/3/), [Python PEPs](https://peps.python.org/pep-0000/), [typing](https://typing.python.org/en/latest/spec/), [PostgreSQL](https://www.postgresql.org/docs/), [FastAPI](https://fastapi.tiangolo.com/), [SQLAlchemy](https://docs.sqlalchemy.org/), [OWASP API Security](https://owasp.org/API-Security/editions/2023/en/0x11-t10/), [RabbitMQ reliability](https://www.rabbitmq.com/docs/reliability), [Redis documentation](https://redis.io/docs/latest/), [Celery](https://docs.celeryq.dev/), [Google SRE monitoring](https://sre.google/sre-book/monitoring-distributed-systems/).
