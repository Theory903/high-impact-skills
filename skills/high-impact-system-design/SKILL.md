---
name: high-impact-system-design
description: Architecture trade-offs and system boundaries — first-pass design of components, data ownership, storage/deployment shape, and the constraint most likely to change the design, under explicit assumptions. Use for "how should this be structured", monolith vs services, sync vs queue, tenant isolation shape, and reviewing a proposed architecture for premature complexity. Not for quantified capacity, consistency, partitioning, hot-key, or failover numbers under real scale, use high-impact-system-design-hardcore; not for build-vs-buy and architecture-as-options over quarters, use high-impact-thinking-cto; not for implementing the endpoint or migration, use high-impact-backend; not for scaling a running backend, use high-impact-backend-scaling.
---

# High-Impact System Design

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · [anti-rework](../../shared/anti-rework.md) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md). Neighbours: [system-design-hardcore](../high-impact-system-design-hardcore/SKILL.md) · [thinking-cto](../high-impact-thinking-cto/SKILL.md) · [backend](../high-impact-backend/SKILL.md) · [backend-scaling](../high-impact-backend-scaling/SKILL.md) · [grilling](../high-impact-grilling/SKILL.md).

## First decision

State the constraint most likely to change the design — volume, latency, consistency, tenancy, team size, cost — before drawing boxes. If scale is unknown, grill first ([grilling](../high-impact-grilling/SKILL.md)): users, requests/day, data size and growth, read/write mix, latency/availability needs, failure tolerance. Still unknown after grilling: make a concrete choice under explicit assumptions, give the break-even condition that would flip it, and a measurement plan to learn which side you are on. "Will it scale?" needs a number: find which resource runs out first and when — the current design may have years left.

## Working rules

### Smallest complete architecture

Choose the smallest architecture satisfying measured or stated requirements plus reliability/security constraints. Distinguish requirements and measured evidence from guesses, and label each assumption with what breaks if it is wrong. Improve the query, index, batch, or data structure before adding a component; add one only for a limit you can state. Starting-point thresholds (labelled, adjust with evidence): one modular deployable until a stated limit — team contention, independent scaling need, isolation requirement — is actually hit; a queue when work is retryable, spiky, or slower than the request budget, not by default; a cache only for hot, read-heavy, staleness-tolerant data with named invalidation.

### Boundaries and ownership

- Locate authoritative rules and cohesive units; each piece of data has one owner that writes it, others read via contract.
- Prefer pure functions for decisions, classes for lifecycle/state/invariants, composition for real variation, narrow interfaces for actual substitution or consumers.
- No factories, base repositories, pass-through services, DI frameworks, inheritance, or microservices without measurable benefit. A boundary must buy independent change, scaling, isolation, or failure containment — name which, or delete it.
- Tenant shape (shared tables with tenant scope, schema-per-tenant, cell, silo) is chosen from isolation, noisy-neighbour, compliance, and operations cost — not fashion; state the migration path if tenancy outgrows the choice.

### Data path

Examine access patterns first: query shapes, indexes, batch vs per-item calls, latency/throughput, resource limits. Caching only with invalidation, bounded memory, tenant isolation, and a freshness statement. Workers/queues only for concrete throughput or isolation needs, with retries, dead letters, backpressure, and observability modelled. Storage choice follows access pattern and consistency need, not résumé value.

### Scale and failure, first pass

Prefer modular deployment; compare vertical scale, partition, cell, or silo only when workload/tenancy/reliability warrants. Budget concurrency; place transaction boundaries where invariants live; timeouts and rate limits on every dependency; idempotency where retries meet effects; recovery and rollback paths named. This is the sketch: the moment the decision needs capacity arithmetic, consistency-model proof, partitioning/hot-key analysis, or failover numbers, hand to [system-design-hardcore](../high-impact-system-design-hardcore/SKILL.md) with the assumptions gathered here.

### Algorithms inside the design

Identify input distributions, required operations, order/duplicates, constraints, worst/average/amortized time and space. Native sets/maps for membership/indexing, single passes, streaming, heap/top-k, bounded queues, binary search, graph traversal, or DP only when suitable. Preserve stability, memory limits, correctness. Optimise I/O and the dominant algorithm, not microscopic syntax; deep algorithm/concurrency work is hardcore-coding.

### Decide, then implement or hand off

Give evidence and why alternatives are worse or premature — the road not taken, with its flip condition. Do not force a pattern or microservice to satisfy a principle. Asked to implement: execute safe in-scope changes (backend leads the build), replace obsolete code in scope, avoid indefinite parallel implementations, preserve migration and rollback. A design that cannot be rolled out incrementally and rolled back is not finished.

### The three-level bar

- **Junior, is it right?** Algorithm correct, complexity fits input size, estimates show their arithmetic.
- **Senior, will it hold?** Hot keys, overload, partial failure, retries, consistency, recovery time, cost at peak.
- **Staff, is it the right thing?** Which choice is hard to undo? Can a requirement be relaxed to delete a whole component? Can this team run it at 3 a.m.?

### Failure modes

- **Resume-driven architecture:** services/queues/caches adopted because they are standard elsewhere, at 1% of the scale that justifies them. Counter: every component names the stated limit it answers.
- **Unknown-scale design:** boxes drawn before volume/latency/consistency are asked; design is unfalsifiable. Counter: grill; assumptions + break-even + measurement plan.
- **Boundary without ownership:** two services write the same data; invariants live nowhere. Counter: one writer per datum, contracts for readers.
- **Cache without invalidation:** freshness bugs that look like random data corruption. Counter: invalidation, TTL, tenant isolation stated before the cache exists.
- **Irreversible first step:** data model or tenancy shape that cannot migrate. Counter: name hard-to-undo choices explicitly; buy reversibility where cheap.

## Worked example

Input: "Design notifications for our SaaS: email + in-app, ~200 tenants, unknown growth. Should we use Kafka and a separate service?"
Decision: boundaries/trade-offs with unknown scale → system-design leads, grill first: messages/day now and plausible ceiling, latency need (seconds vs minutes), ordering/dedup needs, provider limits, team size. Answers: ~5k messages/day, minutes acceptable, one small team.
Bad: Kafka cluster + notification microservice + Redis cache "for scale"; three new systems to run at 3 a.m. for 5k messages/day.
Good: modular monolith module owning notification state, DB outbox table written in the same transaction as the triggering change, one worker polling/claiming rows with retry + dead-letter state, provider call behind a narrow interface, in-app reads from the same table. Assumptions and flip conditions stated: sustained >~50k messages/day, sub-second latency need, or multi-team contention → re-evaluate queue/service split (hardcore for the numbers). Measurement: queue depth, delivery latency, failure rate from day one.
Output shape: constraint + assumptions → chosen shape with ownership → alternatives rejected with flip conditions → failure/recovery sketch → measurement plan → handoff (backend to build, hardcore if numbers harden).

## Gates

- Approval before: adopting a new infrastructure component with running cost, tenancy/data-model choices that are hard to reverse, committing to a vendor whose exit is expensive.
- No design presented without assumptions, flip conditions, and the constraint that would change it; no scale claim without a number or a measurement plan.

## Verification

- Estimates show arithmetic; access patterns checked against query shapes/plans where code exists.
- Failure sketch walked: dependency down, retry storm, partial failure, rollback — each has a named behaviour, not a hope.
- Alternatives and road not taken recorded with reasons; premature components removed, not justified.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-system-design-hardcore | Capacity/consistency/partitioning/failover must be quantified |
| high-impact-backend | The design turns into schema, queries, or workers |
| high-impact-backend-scaling | A running backend must absorb measured load |
| high-impact-thinking-cto | Build-vs-buy or multi-quarter cost/velocity commitment |
| high-impact-grilling | Scale, constraints, or requirements are unknown |
| high-impact-quality | A benchmark or failure test must prove the design |

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md). Official first: the chosen cloud's architecture docs (e.g. AWS Well-Architected Framework, docs.aws.amazon.com) — service limits and managed-service trade-offs; Kubernetes documentation (kubernetes.io/docs) — only if orchestration is genuinely in scope; PostgreSQL documentation (postgresql.org/docs) — what one good database already gives you before adding systems. Books: Martin Kleppmann, *Designing Data-Intensive Applications* (2017) — data-system trade-offs from first principles; Len Bass, Paul Clements & Rick Kazman, *Software Architecture in Practice* (2021) — quality-attribute scenarios and tactics; Sam Newman, *Building Microservices* (2021) — when service boundaries pay and when they don't; Michael T. Nygard, *Release It!* (2018) — stability patterns and production failure modes. Papers: DeCandia et al., "Dynamo" (SOSP, 2007) — availability-first storage; Chang et al., "Bigtable" (OSDI, 2006) — wide-column storage; Ongaro & Ousterhout, "In Search of an Understandable Consensus Algorithm" (USENIX ATC, 2014) — consensus cost; Gilbert & Lynch (2002) — partition trade-offs stated precisely.

## Top 1% vs average

Average draws boxes for hypothetical scale and reaches for queues/microservices by résumé. Top 1% does the arithmetic first, ships the smallest complete architecture (often a monolith module plus outbox and one worker), assigns every datum one owner, walks dependency-down/retry-storm/partial-failure before building, and states the measured flip condition that would justify the next component (Newman; Nygard). Relaxing one requirement to delete a component beats optimising it.

## Output format

Constraint and assumptions (labelled measured vs guessed), chosen boundaries with data ownership, alternatives rejected with flip conditions, failure/recovery sketch, measurement plan, gates pending, handoff lead.
