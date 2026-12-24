---
name: high-impact-quality
description: "Investigate CI failures, review diffs and verify releases. Use for test design, TDD, strict typing, observability, lint, dependency support, regression evidence and checking claims of completion. Not for building new features (use high-impact-coding)."
---

# High-Impact Quality

## First decision
Tie each check to the change it can detect. Start a review with actionable findings by impact and location. Start a fix with a reproducible failure. Keep a verification request read-only unless the user asks for repairs. See [Evidence for a release decision](references/decision-guide.md) for edge cases and worked examples.

## Think it through
Do this quietly before acting. Scale it to the task: seconds for a one-line fix, real effort for a costly or hard-to-reverse choice. Show the conclusion and its reason, not the steps.

1. **Real problem.** Work out what the person needs to be true when you finish, and why now. If the request is a proposed fix, check it against the cause.
2. **Evidence.** Look at the real diff, failing output, environment and behavior at risk before forming a view. Know which parts you saw and which you assume.
3. **Paths.** Consider different kinds of answer, including doing nothing, removing something or reusing what exists. For an obvious small task, skip this.
4. **Shortest complete path.** Take the one with the fewest moving parts that fully solves the problem, including its failure cases. Short never means dropping a check that protects people, money or data.
5. **Prove it.** Try to break your own answer, then check it against step 1. If the evidence disagrees, change the answer.

**What the request may hide:** "Make CI green" means make the change safe. A flaky or failing test is evidence; learn what it says before touching it.

**Shortest path here:** Reproduce it, find the first wrong state and fix that. Add the one test that would have caught it, at the lowest level that can.

Pass all three levels before you finish. Raise only what changes the result; do not widen the scope on your own.

- **Junior, is it right?** The checks ran on the final code; the new test fails without the fix; results are reported exactly.
- **Senior, will it hold?** Untested paths, mocks that hide the defect, timing, shared state, compatibility and rollback.
- **Staff, is it the right thing?** Which failure would hurt most, and would we notice? Why did this reach review, and which tests cost more than they protect?

## Bring in support
This skill leads and owns the result. Call a supporting skill only when its condition is true; most small tasks need none.

| Support | Call it when |
|---|---|
| `high-impact-backend` | The root cause is in data, access or a worker |
| `high-impact-frontend-performance` | Proof needs a real browser |
| `high-impact-control-flow` | The code is too tangled to test |
| `high-impact-system-design` | The failure appears only under load |

Load it by name with your skill tool, or read `../<skill-name>/SKILL.md`. Give it one specific question and what you already know, use its answer, then return here. If the main problem turns out to belong to it, say so and let it lead. A supporting skill does not call the lead back or start its own chain. If another installed skill fits a specific tool or file type better, use that; if a skill is missing, continue with the rules here.

## Working rules
Prove what changed, and preserve contracts. Formatting and lint are necessary hygiene where configured, never a substitute for semantic refactoring or testing. Consult high-impact-coding shared production-quality.md, python-standards.md and bpi-quality.md when available.

## Quality protocol

- Read existing runtime/lockfile/toolchain, project instructions, CI and baseline checks. Use supported stable compatible versions; verify official docs for version-sensitive decisions and avoid unsolicited upgrades.
- Identify contracts for public interfaces, schemas, domain values, nullability, exceptions and external data; type precisely. Fix root type mismatches; do not add Any/cast/ignore/assert merely to suppress a check.
- Test observable behavior and invariants, not private implementation details. Capture regressions, exercise negative and boundary inputs, access policy, transaction rollback, state/concurrency and idempotency as appropriate. Use real API/DB/worker integration where consequential; do not weaken expectations, substitute mocks just to pass or remove failing meaningful tests.
- Apply existing formatter/linter/type checker; fix introduced issues and real scope-appropriate existing violations. Don't claim lint-clean after ignoring rules; report configured rules, any explicit exclusions, pre-existing failures and rationale. Never create blanket ignores or lower thresholds to claim success.
- Use concise meaningful domain naming; eliminate obvious/redundant comments while documenting real invariants, why, units, concurrency and external contracts. Maintain established structured logging at operational boundaries, safe correlation context, appropriate severity and no secrets; avoid noisy debug traces.
- Inspect semantic diff, dependency and resource behavior; separate meaningful logic changes from mechanical formatting, remove justified dead code and ensure obsolete callers/tests are updated.
- Run applicable checks against exact final working tree after last edit: formatting check, configured lint, strict typing, unit/integration/build/end-to-end suites as available. For unavailable infrastructure report command, blocker and remaining verification, never infer a passing result. Preserve user changes; do not publish or deploy without authorization.

## Final verification report

Record actual commands/results/counts, scope, baseline vs final failures, test skips, explicit rule exceptions, whether integration used real dependencies, verified behavior and unresolved risks. If only a subset ran, label it subset. Earlier test results do not establish the latest source state. No fixed target line count or code coverage percentage unless the project requires it; test the actual risk. Never claim repository-wide perfection just because automated checks pass.
