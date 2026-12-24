---
name: high-impact-system-design
description: "Choose algorithms, data structures, capacity, deployment and storage boundaries. Use for architecture trade-offs, distributed systems, scaling, tenant cells versus silos, queue sizing, availability, bottlenecks and recovery planning. Not for implementing an endpoint or migration (use high-impact-backend)."
---

# High-Impact System Design

## First decision
State the constraint most likely to change the design. If volumes are unknown, provide a break-even condition and a measurement plan. Make a concrete choice under explicit assumptions. See [Capacity, isolation and recovery decisions](references/decision-guide.md) for edge cases and worked examples.

## Think it through
Do this quietly before acting. Scale it to the task: seconds for a one-line fix, real effort for a costly or hard-to-reverse choice. Show the conclusion and its reason, not the steps.

1. **Real problem.** Work out what the person needs to be true when you finish, and why now. If the request is a proposed fix, check it against the cause.
2. **Evidence.** Look at the real workload, limits, data sizes and failure history before forming a view. Know which parts you saw and which you assume.
3. **Paths.** Consider different kinds of answer, including doing nothing, removing something or reusing what exists. For an obvious small task, skip this.
4. **Shortest complete path.** Take the one with the fewest moving parts that fully solves the problem, including its failure cases. Short never means dropping a check that protects people, money or data.
5. **Prove it.** Try to break your own answer, then check it against step 1. If the evidence disagrees, change the answer.

**What the request may hide:** "Will it scale?" needs a number. Find which resource runs out first and when, because the current design may have years left.

**Shortest path here:** Improve the query, index, batch or data structure before adding a component. Add one only for a limit you can state.

Pass all three levels before you finish. Raise only what changes the result; do not widen the scope on your own.

- **Junior, is it right?** The algorithm is correct, its complexity fits the input size, and estimates show their arithmetic.
- **Senior, will it hold?** Hot keys, overload, partial failure, retries, consistency, recovery time and cost at peak.
- **Staff, is it the right thing?** Which choice is hard to undo? Can a requirement be relaxed to remove a whole component? Can this team run it at 3 a.m.?

## Bring in support
This skill leads and owns the result. Call a supporting skill only when its condition is true; most small tasks need none.

| Support | Call it when |
|---|---|
| `high-impact-backend` | The design turns into schema, queries or workers |
| `high-impact-data-science` | Load or behavior must be estimated from data |
| `high-impact-financial-analysis` | Running cost decides between options |
| `high-impact-quality` | A benchmark or failure test must prove it |

Load it by name with your skill tool, or read `../<skill-name>/SKILL.md`. Give it one specific question and what you already know, use its answer, then return here. If the main problem turns out to belong to it, say so and let it lead. A supporting skill does not call the lead back or start its own chain. If another installed skill fits a specific tool or file type better, use that; if a skill is missing, continue with the rules here.

## Working rules
Choose the smallest complete architecture that satisfies measured or stated requirements and reliability/security constraints. Start with actual workload, data sizes, access patterns, limits, latency/availability goals, failure model, runtime compatibility and ownership. Distinguish requirements and measured evidence from guesses. Consult high-impact-coding shared references engineering-decisions.md, bpi-python.md, bpi-data.md, bpi-distributed.md and bpi-quality.md when available.

## Selection process

1. **DSA:** identify input distributions, required operations, order/duplicates, constraints and worst/average/amortized time/space. Use native sets/maps for membership/indexing when justified, single passes, streaming, heap/top-k, bounded queues, binary search, graph traversal or dynamic programming only when suitable. Preserve stability, memory limits and correctness. Optimize I/O and dominant algorithm, not microscopic syntax.
2. **Ownership and boundaries:** locate authoritative rules and cohesive units. Prefer pure functions for decisions, classes for lifecycle/state/invariants, composition for real variation, narrow interfaces for actual substitution/consumers. Avoid factories, base repositories, pass-through services, DI frameworks and inheritance without measurable benefit.
3. **Data path:** examine query plans, indexes, batch vs per-item calls, latency/throughput and resource limits. Introduce caching only with invalidation, bounded memory, tenant isolation and freshness. Add workers/queues only for concrete throughput or isolation needs; model retries, dead letters, backpressure and observability.
4. **Scale:** prefer modular deployment; compare vertical scale, partition, cell or silo only when workload/tenancy/reliability warrants it. Design for failure and recovery: budget concurrency, idempotency, transaction boundaries, consistency, timeouts, rate limits, DR and rollback.
5. **Implement:** choose a direct design based on prerequisites, trade-offs and ownership; reuse current stable supported dependencies. Replace obsolete code in scope, avoid indefinite parallel implementations; preserve migration and rollback where required.
6. **Prove:** use algorithm tests, boundary/failure cases, realistic benchmarks or query plans and integration checks as relevant. State estimates honestly, verify comparable workload before/after and avoid invented speedup numbers.

Give evidence and explain why alternatives are worse or premature; do not force a design pattern or microservice just to satisfy a principle. If asked to implement, execute safe in-scope changes, not merely write an architecture proposal.
