---
name: high-impact-agent-orchestration
description: Design and run multi-agent workflows — prompt chaining, parallel fan-out, routing, orchestrator-workers and evaluator-optimizer loops, with worktree isolation, proof gates and cost routing. Use when a task is too big, parallelisable, or quality-critical for one agent pass, and when agents must prove their work (failing-test-first, proof-before-merge gates). Not for a single straightforward task, do it directly; not for RAG quality measurement, use high-impact-rag-evals; not for security vetting of agents/tools, use high-impact-security.
---

# High-Impact Agent Orchestration

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md).

## First decision

Pick the simplest pattern that fits, in this order: single agent → prompt chain (fixed sequential steps) → routing (classify, then specialist) → parallel fan-out (independent subtasks) → orchestrator-workers (dynamic decomposition) → evaluator-optimizer (generate, critique, revise). Escalate only when the simpler pattern demonstrably fails on quality, latency, or context limits. More agents means more cost, latency, and failure modes — justify each one.

## Working rules

1. **Decompose by independence, not by topic.** Fan out only subtasks with no shared mutable state and clear input/output contracts. Sequential dependencies belong in a chain, not a swarm.
2. **Give every worker a tight brief:** objective, inputs, output format, constraints, budget (tokens/time/retries), and what "done" looks like.
3. **Isolate parallel code work in worktrees/branches.** One writer per file set; workers never edit the same files concurrently. Merge through review, not by copying over each other's changes.
4. **Checker ≠ builder.** The agent that produced work never grades it. Verification uses a separate agent, deterministic tests, or both — with the original spec, not the builder's summary of it.
5. **Proof gate before "done":** for code, a test that failed before the change and passes after (or an equivalent before/after artefact). For research/writing, cited sources checked against claims. No proof, no completion claim.
6. **Bound every loop.** Evaluator-optimizer and retry loops get a max iteration count, a no-progress exit, and a cost ceiling.
7. **Tier models by role, escalate on evidence.** The strongest available tier plans, decomposes, and verifies; cheaper/faster tiers explore, build, test, and review against a rubric. Escalate a worker's tier only when verification fails or judgement proves load-bearing — never by default, and never run the strong tier on rubric-gradable work. Judge the setup by **cost per verified outcome** (total spend ÷ deliverables that passed their proof gate), not cost per token: a cheap run that fails verification twice is the expensive one.
8. **Balancer/allowance caution:** never design around evading rate limits, quotas, or billing allowances (account rotation, request splitting to dodge caps). Respect provider limits; if capacity is the bottleneck, say so and propose a legitimate plan change.
9. **Handle partial failure explicitly.** One worker failing should degrade the result gracefully: report what completed, what did not, and whether the remainder is still usable. Never silently present partial output as complete.
10. **Keep state in files, not vibes.** Plans, contracts, and results live in durable artefacts workers can re-read after compaction or restart; chat context alone is not a coordination layer. Treat the compaction threshold as a tunable, not a default: compact early (~40% of context) for routine work so summaries stay faithful, later (~60%) for large tasks whose working set would be mangled by summarising — and write goal, decisions, and open threads to state files *before* either threshold, so compaction loses chatter, never state.
11. **Parallelism is earned, not assumed.** Fan out only disjoint slices with no shared mutable state; exactly one merge owner integrates shared files, numbering, and totals (parallel workers return results, never assign shared identifiers); checker ≠ builder always. More agents ≠ better — each added agent must pay for its coordination cost in verified output.

## Gates — stop and get explicit approval

- Spawning agents that will spend significant money, send messages, publish, merge, or touch client/production data.
- Any worker action that is irreversible or externally visible.
- Raising budgets, iteration caps, or model tiers beyond what was agreed when a loop is not converging. Approval covers the named workflow and budget, not open-ended runs.

## Verification

- Each worker output checked against its contract by someone/something other than its author; proof-gate artefacts attached, not described.
- Merge conflicts, duplicated work, and contradictory outputs resolved explicitly — never averaged away.
- Total cost, latency, and failure count reported against the estimate, as cost per verified outcome; if orchestration cost more than a single pass would have, say so.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-security | Tool/data access per agent |
| high-impact-quality | Checker design and proof gates |

## Worked example (hypothetical)

Input: audit 40 vendor documents for pricing, security, and exit terms before a renewal decision. Decision: parallel fan-out, one worker per document set with identical extraction schema, no shared writes; a separate checker re-opens sources for load-bearing claims; parent synthesises contradictions instead of averaging them. Bad: one agent summarises all 40 from memory, or workers edit one shared table. Output shape: pattern and why, worker briefs, isolation, proof gate, checker, merged result with partial failures, cost.

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md). Practitioner first (no standard governs agent topology): Anthropic, "Building effective agents" (2024) — the chain/routing/parallel/orchestrator-workers/evaluator-optimizer vocabulary and simplest-pattern-first escalation; the chosen provider's own agent/tool documentation — current limits, pricing and rate caps, verified live. Books: Chip Huyen, *AI Engineering* (2025) — evaluation and architecture trade-offs for foundation-model systems; Stuart Russell & Peter Norvig, *Artificial Intelligence: A Modern Approach* (4th ed., 2020) — agent/search/multi-agent foundations under the LLM layer; Michael T. Nygard, *Release It!* (2018) — timeouts, bulkheads and failure containment between workers. Papers: Shunyu Yao et al., "ReAct: Synergizing Reasoning and Acting in Language Models" (ICLR, 2023) — the reason-act-observe worker loop; Noah Shinn et al., "Reflexion: Language Agents with Verbal Reinforcement Learning" (NeurIPS, 2023) — critique-and-retry loops and their limits; Mert Cemri et al., "Why Do Multi-Agent LLM Systems Fail?" (2025) — empirically derived failure taxonomy (specification, misalignment, verification) for checker and brief design.

## Output format

```text
Pattern chosen: <pattern> — why simpler options were insufficient
Decomposition: worker → brief, inputs, output contract, budget
Isolation: worktrees/branches/file ownership
Proof gate: failing→passing evidence per deliverable
Checker: who/what verified, independent of builders
Result: merged output + partial failures, if any
Cost: actual vs estimate (tokens/time/money)
```

## Reel-refined rules: departments, logbooks, proof

- **Permanent human gates:** publishing, spending, sending and client-facing output never become fully autonomous by default; autonomy is earned gate by gate.
- **Department memory + logbook:** each agent/department keeps memory files and a decision log; manage by feedback at correction speed, not by plan worship. One department maximum to start.
- **Proof before merge:** a change is kept only with evidence — e.g. test fails without it, passes with it. Human-decision inbox for blockers; route work by outcome history and expiring allowance only within caps.
- Agent count is not capability. 'N agents run the company' claims need deliverables, gates and logs before belief.
