---
name: high-impact-quality
description: Testing strategy, CI failure investigation, diff review, and release confidence for software changes — reproduce the failure, find the first wrong state, add the regression test that would have caught it, and report exact commands and results. Use when CI fails (including fails only on main), tests are flaky, a diff needs review, typing/lint gates block a merge, or a completion claim needs checking. Not for designing agent proof gates or delegation checks, use high-impact-agent-orchestration; not for evaluating live LLM/agent outputs with rubrics or blind judging, use high-impact-live-evals; not for building the feature itself, use high-impact-coding.
---

# High-Impact Quality

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · [quality-floor](../../shared/quality-floor.md) · [anti-rework](../../shared/anti-rework.md) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md). Neighbours: [agent-orchestration](../high-impact-agent-orchestration/SKILL.md) owns agent proof gates; [live-evals](../high-impact-live-evals/SKILL.md) owns LLM output rubrics.

## First decision

Tie each check to the change it can detect. A review starts with actionable findings ordered by impact and location; a fix starts with a reproducible failure; a verification request stays read-only unless repairs were asked for. "Make CI green" means make the change safe — a failing or flaky test is evidence, and what it says is learned before it is touched. State which mode applies (investigate, review, verify, repair) before running anything, because the mode decides what may be changed.

## Working rules

### Reproduce before repairing

- Read the real diff, failing output, environment, and behaviour at risk before forming a view; separate what was seen from what is assumed.
- Reproduce the failure on demand, or narrow it to the smallest command, input, or commit that still fails. "Fails only on main" is a clue, not a mystery: diff main against the last green commit, check merge-order effects, shared state, test ordering, time, and environment drift before blaming the newest code.
- Find the first wrong state, not the loudest symptom. Fix that; symptom patches that green the pipeline while the defect survives are rework with interest.

### Test design

- Test observable behaviour and invariants, not private implementation details. Cover the regression, negative and boundary inputs, access policy, transaction rollback, concurrency, and idempotency where the change touches them.
- Add the one test that would have caught the defect, at the lowest level that can: unit before integration, integration before end-to-end. It must fail without the fix and pass with it — verify both directions.
- Use real API, database, or worker integration where the risk is consequential. Mocks that hide the defect, weakened expectations, and deleted meaningful tests are failures disguised as passes.
- No fixed coverage target unless the project requires one; test the actual risk. A suite that costs more than it protects is itself a finding.

### Typing, lint, and contracts

- Identify contracts first: public interfaces, schemas, domain values, nullability, exceptions, external data. Type precisely at those boundaries.
- Fix root type mismatches. Adding `Any`, casts, ignore comments, or assertions merely to suppress a check moves the defect to runtime.
- Apply the project's configured formatter, linter, and type checker; fix introduced issues and real in-scope violations. Never create blanket ignores or lower thresholds to claim success, and never claim lint-clean after ignoring rules — report configured rules, explicit exclusions, and pre-existing failures with rationale.
- Formatting and lint are hygiene, never a substitute for semantic refactoring or testing. Separate mechanical formatting from logic changes in the diff so review stays possible.

### Review discipline

- Inspect the semantic diff: dependency and resource behaviour, dead code, obsolete callers and tests, structured logging at operational boundaries with safe correlation context and no secrets.
- Three passes, scaled to risk: is it right (checks ran on final code, results exact)? Will it hold (untested paths, timing, shared state, compatibility, rollback)? Is it the right thing (which failure hurts most, would we notice, why did this reach review)?
- Raise only what changes the result. Do not widen scope unilaterally; note out-of-scope findings separately instead of fixing or burying them.

### Failure modes

- **Green by weakening:** expectations loosened, tests skipped or deleted, thresholds lowered, retries added to mask flakiness. Detect by diffing the test changes as hard as the code changes.
- **Stale proof:** results from before the last edit presented as current. Any edit after the run invalidates the run.
- **Subset as whole:** one passing file reported as a passing suite; unavailable infrastructure reported as passing. Label subsets, name blockers, never infer a result.
- **Flake dismissal:** intermittent failure rerun until green with no owner. A flake is a defect in code, test, or environment; quarantine only with a named owner and expiry (starting point: two weeks), never silently.
- **Coverage theatre:** percentage chased while the risky path stays untested.

## Worked example

Input: "CI fails on main since yesterday; branches are green." Decision: investigate mode, read-only first. Bisect main to the first red commit; the merge combined two branches that each passed alone — one renamed a field, the other added a reader of the old name. Reproduce with the single failing integration test, fix the reader, add a contract test at the schema boundary that fails on the pre-fix code. Bad output: "reran CI, it's green now, probably flaky." Good output: first red commit, root cause in one sentence, the new test shown failing without and passing with the fix, exact final commands with counts, and the merge-order gap named as a process finding.

## Gates

- Approval before: publishing, deploying, merging, deleting or quarantining tests, lowering any quality threshold, or adding blanket lint/type ignores.
- No completion claim without checks run against the exact final working tree after the last edit.
- Preserve the user's uncommitted changes; never overwrite them to get a clean run.

## Verification

- Report actual commands, results, and counts; baseline versus final failures; skips; explicit rule exceptions; whether integration used real dependencies; verified behaviour; unresolved risks.
- Confirm the new regression test fails without the fix. Confirm no expectation was weakened to pass.
- If infrastructure is unavailable, report the command, the blocker, and the remaining verification. Earlier results do not establish the latest source state, and passing checks never justify claiming repository-wide perfection.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-backend-scaling | The failure appears only under load, pooling, or queue pressure |
| high-impact-system-design-hardcore | The defect is structural — consistency, partitioning, failover |
| high-impact-security | The finding touches auth, secrets, or access policy |
| high-impact-live-evals | The thing being judged is LLM/agent output quality, not code correctness |
| high-impact-agent-orchestration | The check itself is an agent proof gate or checker contract |

## Source map (verify live, cite in output)

Follow [source-of-truth](../../shared/source-of-truth.md). Official: ISO/IEC/IEEE 29119 software-testing series (current parts 2021–2024) — for test-process/technique vocabulary when a contract or policy names a standard; never cargo-cult its documentation. Books: Glenford J. Myers, *The Art of Software Testing* (1979) — boundary/equivalence test design; Kent Beck, *Test-Driven Development: By Example* (2002) — failing regression test before the fix; Michael C. Feathers, *Working Effectively with Legacy Code* (2004) — seams/characterisation tests for untested code. Paper: Luo, Hariri, Eloussi & Marinov, "An Empirical Analysis of Flaky Tests," FSE 2014 — classify async-wait/concurrency/order-dependency before rerunning or quarantining.

## Top 1% vs average

Average reruns red CI until green, chases coverage %, mocks away the defect, and reports "tests pass." Top 1% reproduces the smallest failure, finds the first wrong state, proves fail-before/pass-after on the exact final tree, treats every flake as evidence with a named cause, and reports exact commands, counts, skips and residual risk.

## Output format

Mode and scope first, then findings by impact with locations, or root cause with reproduction. Then: fix and regression test (fail-before/pass-after), exact commands with results and counts, baseline versus final, exceptions and skips, unresolved risks, next action and owner.
