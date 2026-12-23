---
name: high-impact-system-design
description: "Choose algorithms, data structures, capacity, deployment and storage boundaries. Use for architecture trade-offs, distributed systems, scaling, tenant cells versus silos, queue sizing, availability, bottlenecks and recovery planning. Not for implementing an endpoint or migration (use high-impact-backend)."
---

# High-Impact System Design

## First decision
State the constraint most likely to change the design. If volumes are unknown, provide a break-even condition and a measurement plan. Make a concrete choice under explicit assumptions. See [Capacity, isolation and recovery decisions](references/decision-guide.md) for edge cases and worked examples.

Choose the smallest complete architecture that satisfies measured or stated requirements and reliability/security constraints. Start with actual workload, data sizes, access patterns, limits, latency/availability goals, failure model, runtime compatibility and ownership. Distinguish requirements and measured evidence from guesses. Consult high-impact-coding shared references engineering-decisions.md, bpi-python.md, bpi-data.md, bpi-distributed.md and bpi-quality.md when available.

## Selection process

1. **DSA:** identify input distributions, required operations, order/duplicates, constraints and worst/average/amortized time/space. Use native sets/maps for membership/indexing when justified, single passes, streaming, heap/top-k, bounded queues, binary search, graph traversal or dynamic programming only when suitable. Preserve stability, memory limits and correctness. Optimize I/O and dominant algorithm, not microscopic syntax.
2. **Ownership and boundaries:** locate authoritative rules and cohesive units. Prefer pure functions for decisions, classes for lifecycle/state/invariants, composition for real variation, narrow interfaces for actual substitution/consumers. Avoid factories, base repositories, pass-through services, DI frameworks and inheritance without measurable benefit.
3. **Data path:** examine query plans, indexes, batch vs per-item calls, latency/throughput and resource limits. Introduce caching only with invalidation, bounded memory, tenant isolation and freshness. Add workers/queues only for concrete throughput or isolation needs; model retries, dead letters, backpressure and observability.
4. **Scale:** prefer modular deployment; compare vertical scale, partition, cell or silo only when workload/tenancy/reliability warrants it. Design for failure and recovery: budget concurrency, idempotency, transaction boundaries, consistency, timeouts, rate limits, DR and rollback.
5. **Implement:** choose a direct design based on prerequisites, trade-offs and ownership; reuse current stable supported dependencies. Replace obsolete code in scope, avoid indefinite parallel implementations; preserve migration and rollback where required.
6. **Prove:** use algorithm tests, boundary/failure cases, realistic benchmarks or query plans and integration checks as relevant. State estimates honestly, verify comparable workload before/after and avoid invented speedup numbers.

Give evidence and explain why alternatives are worse or premature; do not force a design pattern or microservice just to satisfy a principle. If asked to implement, execute safe in-scope changes, not merely write an architecture proposal.
