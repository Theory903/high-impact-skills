---
name: high-impact-quality
description: "Investigate CI failures, review diffs and verify releases. Use for test design, TDD, strict typing, observability, lint, dependency support, regression evidence and checking claims of completion. Not for building new features (use high-impact-coding)."
---

# High-Impact Quality

## First decision
Tie each check to the change it can detect. Start a review with actionable findings by impact and location. Start a fix with a reproducible failure. Keep a verification request read-only unless the user asks for repairs. See [Evidence for a release decision](references/decision-guide.md) for edge cases and worked examples.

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
