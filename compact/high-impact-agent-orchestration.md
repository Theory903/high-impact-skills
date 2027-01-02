---
name: high-impact-agent-orchestration
source: ../skills/high-impact-agent-orchestration/SKILL.md
---
# high-impact-agent-orchestration (compact; full wins)
PURPOSE: design/run multi-agent workflows: chaining, fan-out, routing, orchestrator-workers, evaluator-optimizer; worktree isolation, proof gates, cost routing. USE: too big|parallelisable|quality-critical for 1 pass; agents prove work (failing-test-first|proof-before-merge).
NOT-FOR: single straightforward task->direct; RAG quality->high-impact-rag-evals; agent/tool security vetting->high-impact-security.
SHARED: ../shared/reasoning-protocol.md, output-formats.md; gates fast-cheap-routing.md.
LIM: simplest pattern first; every agent justified (cost+latency+failure modes); loops bounded max-iter+no-progress-exit+cost-ceiling; budget tokens/time/retries per worker.
PF: [ ] simpler pattern demonstrably FAIL quality|latency|context EXPECT evidence before escalate
    [ ] subtasks independent, no shared mutable state, I/O contracts clear
NORMAL pattern order: single -> prompt-chain(fixed seq) -> routing(classify->specialist) -> parallel fan-out(independent) -> orchestrator-workers(dynamic decomp) -> evaluator-optimizer(generate->critique->revise).
1 decompose by independence, !=topic; fan-out ONLY no shared mutable state+clear contracts; sequential deps=>chain, !=swarm.
2 worker brief tight: objective/inputs/OUT/constraints/budget/done-def.
3 parallel code: worktrees/branches isolate; 1 writer/file-set; never concurrent same-file edit; merge via review, !=copy-over.
4 G/CHK checker!=builder; separate agent|deterministic tests|both; verify vs original spec, !=builder summary.
5 G/EVID proof before done: code=test FAIL-before/PASS-after|equiv artefact; research/writing=cited sources checked vs claims. No proof=>no completion claim.
6 bound loops (above). 7 tier by role: strongest=plan/decompose/verify; cheap/fast=explore/build/test/review vs rubric; escalate tier ONLY on verification failure|load-bearing judgement, !=default; strong never rubric-gradable. Metric=cost/verified-outcome (spend/passed proof gates), !=cost/token.
8 !WARN never design evading rate-limits/quotas/billing allowances (account rotation, split-to-dodge caps); respect provider limits; capacity bottleneck=>say so+propose legitimate plan change.
9 partial failure explicit: report completed|not|remainder usable?; never present partial as complete silently.
10 state in durable files; chat != coordination layer. Compaction threshold tunable: ~40% routine (faithful summaries), ~60% large working set; write goal/decisions/open-threads to state files BEFORE threshold — compaction loses chatter, never state. 11 parallelism earned: disjoint slices only, no shared mutable state; exactly 1 merge owner for shared files/numbering/totals (workers return results, never assign shared IDs); checker!=builder; each agent pays coordination cost in verified output.
GATES !WARN G/APPR explicit: spawn agents spending significant money|send|publish|merge|touch client/prod data; any irreversible|externally-visible worker act; raise budgets/iter-caps/model-tiers >agreed when loop not converging. Approval=named workflow+budget, !=open-ended.
CHK: [ ] each output vs contract by !=author, proof artefacts attached !=described EXPECT OK/FAIL
     [ ] merge conflicts/duplicates/contradictions resolved explicit, !=averaged
     [ ] cost/latency/failure-count vs estimate as cost/verified-outcome; orchestration >single-pass cost=>say so
SUP: high-impact-security (tool/data access per agent); high-impact-quality (checker design/proof gates).
OUT: Pattern chosen+why simpler insufficient | Decomposition worker->brief/inputs/contract/budget | Isolation worktrees/branches/file-ownership | Proof gate FAIL->PASS per deliverable | Checker who/what independent | Result merged+partial failures | Cost actual vs estimate tokens/time/money.
EX: audit 40 vendor docs -> parallel fan-out, identical schema, no shared writes, separate checker re-opens sources, parent synthesises contradictions; BAD 1 agent from memory|shared-table edits. OUT pattern|briefs|isolation|proof|checker|result+failures|cost.
REEL-REFINED: **Permanent human gates:** publishing, spending, sending and client-facing output never become fully autonomous by default; autonomy is earned gate by gate. | **Department memory + logbook:** each agent/department keeps memory files and a decision log; manage by feedback at correction speed, not by plan worship. One department maximum to start. | **Proof before merge:** a change is kept only with evidence — e.g. test fails without it, passes with it. Human-decision inbox for blockers; route work by outcome history and expiring allowance only within caps. | Agent count is not capability. 'N agents run the company' claims need deliverables, gates and logs before belief.
SRC: SKILL.md Source map (Anthropic Building effective agents/provider docs > Huyen/Russell-Norvig/Nygard > Yao/Shinn/Cemri); hierarchy shared/source-of-truth.md — verify live, cite in output.
