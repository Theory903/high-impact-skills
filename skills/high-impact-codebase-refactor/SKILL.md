---
name: high-impact-codebase-refactor
description: "Audit or refactor an entire repository, multiple packages or all modules for duplication, semantic defects, unnecessary layers and technical debt. Use for whole-codebase DRY, KISS, SOLID and YAGNI work, including scope reconciliation. Not for one function or branch (use high-impact-control-flow); reviewing a single diff (use high-impact-quality)."
---

# High-Impact Codebase Refactor

## First decision
Distinguish an audit from requested edits. For Git projects optionally run the read-only [scope inventory](scripts/scope_inventory.py) to establish the starting file list. Track findings separately from paths. See [Scope reconciliation and safe batching](references/decision-guide.md) for edge cases and worked examples.

## Think it through
Do this quietly before acting. Scale it to the task: seconds for a one-line fix, real effort for a costly or hard-to-reverse choice. Show the conclusion and its reason, not the steps.

1. **Real problem.** Work out what the person needs to be true when you finish, and why now. If the request is a proposed fix, check it against the cause.
2. **Evidence.** Look at the real code, callers, tests and history before forming a view. Know which parts you saw and which you assume.
3. **Paths.** Consider different kinds of answer, including doing nothing, removing something or reusing what exists. For an obvious small task, skip this.
4. **Shortest complete path.** Take the one with the fewest moving parts that fully solves the problem, including its failure cases. Short never means dropping a check that protects people, money or data.
5. **Prove it.** Try to break your own answer, then check it against step 1. If the evidence disagrees, change the answer.

**What the request may hide:** "Clean up the code" usually means changes are slow or bugs keep returning. Find the rule that lives in five places or the module everyone is afraid to touch.

**Shortest path here:** Delete first, then merge duplicates into the existing owner, then simplify what remains. Make small batches that each leave the code working.

Pass all three levels before you finish. Raise only what changes the result; do not widen the scope on your own.

- **Junior, is it right?** Every function in scope was read; names are clear; dead code is gone; behavior is unchanged and tested.
- **Senior, will it hold?** Hidden callers, differences between near-identical copies, error order, data already stored, and which "bug" someone depends on.
- **Staff, is it the right thing?** Which few changes remove most of the future cost? Which boundary is wrong? What should be left alone because it is stable and rarely touched?

## Bring in support
This skill leads and owns the result. Call a supporting skill only when its condition is true; most small tasks need none.

| Support | Call it when |
|---|---|
| `high-impact-control-flow` | A hotspot is branching or state logic |
| `high-impact-backend` | A finding touches queries, transactions or access |
| `high-impact-frontend` | A finding touches UI modules |
| `high-impact-system-design` | A boundary or data structure is wrong |
| `high-impact-quality` | A batch needs tests before or proof after |

Load it by name with your skill tool, or read `../<skill-name>/SKILL.md`. Give it one specific question and what you already know, use its answer, then return here. If the main problem turns out to belong to it, say so and let it lead. A supporting skill does not call the lead back or start its own chain. If another installed skill fits a specific tool or file type better, use that; if a skill is missing, continue with the rules here.

## Working rules
Treat the requested scope as an execution contract. A whole-codebase request means cover the codebase's authored modules and applicable tests/config, not just the last edited file or a formatter run. Review all scoped code, but modify only justified findings. Do not turn an implementation request into a menu of future offers. Never infer authorization to publish or deploy from an instruction to refactor; honor repository instructions and user scope.

## Non-negotiable bar

- **Read the code.** Lint, type and test runs are the floor and the last step, never the audit. Read every authored function in scope, with its callers. "Baseline-verified" or "passed Ruff" means **not reviewed**.
- **Finish the scope.** Do not report completion while any module is unread. If you must stop, say "incomplete", list the unread modules and continue from there next time.
- **Hunt real problems** with [Deep audit](references/deep-audit.md): business gaps, broken logic, TODOs and stubs, duplication, bloat and bad names. Run it on every module.
- **Smallest code wins.** Fix each problem by the shortest correct path: delete, then reuse what exists, then the standard library or framework, then new code. No new layer, class or option without a present need.
- **Name for meaning.** Follow the repository's and language's conventions; a name should say what the thing is or does in business terms.

## Execution protocol

1. **Scope and baseline:** inspect project instructions, tracked tree, module map, entry points, interfaces, dependencies, test tooling and existing user edits. Define included/excluded paths explicitly (e.g. generated/vendor code, dependency caches, immutable historical migrations). Include migrations/config/tests in review when they affect the runtime contract; do not rewrite applied migration history. Capture reproducible checks on the baseline or document why unavailable.
2. **Inventory and classify:** enumerate every in-scope module or package; inspect authored business logic, routes, services, models, schemas, jobs, repositories, integrations, workers and UI if within scope. Use grep/AST/lint/complexity tools as leads, not diagnosis. Read candidate functions and callers and identify repeated rules, nested branches, redundant transformations, pass-through layers, dead paths, type/validation gaps, query amplification, duplicated effects, security/state problems and missing tests. Mark clean areas as reviewed/no justified change.
3. **Prioritize by impact:** correctness and integrity first, then maintainability, then performance evidence, then cosmetic cleanup. For each actionable finding capture path/symbol, invariant, impact, chosen pattern, compatibility constraints and verification. Distinguish confirmed defects from suspicions; do not change uncertain permissions, workflows or public contracts blindly.
4. **Execute batches:** use high-impact-control-flow for semantic branch reduction; high-impact-backend for backend/data/workflow changes; high-impact-system-design for structural/algorithm decisions; high-impact-quality for validation. Load specialists by installed name when available; their guidance is not a requirement to spawn agents. Maintain the ledger across batches. Capture regression tests first as feasible, implement at the authoritative owner, remove superseded paths, update callers, retain user edits, run focused tests. Continue to the next eligible finding without asking the user to select it. Ask only for consequential ambiguity/approval; continue independent safe work where possible.
5. **Reconcile coverage:** audit the complete final diff and reconcile the inventory against all scoped areas. Re-scan for residual duplicated business rules, unreachable logic, stale references and unused abstractions; review whether changes actually simplified data/control flow. Separate semantic changes from lint/format, and don't force code changes in clean modules.
6. **Verify final state:** run applicable repository-configured lint, formatter check, type-check, build, full affected suites/integration checks on the final working tree (not an earlier revision). Compare with baseline and identify failures, skips, unavailable dependencies and pre-existing issues. Do not weaken checks or introduce global ignores to claim clean. Use approved, narrow existing exceptions only with justification.

## Completion ledger

Track scope in task state or a repository-approved planning file; don't leave auxiliary files in source just for reporting.

| Area or file group | Reviewed evidence | Status | Finding/change | Verification/blocker |
|---|---|---|---|---|
| Actual scoped path | Symbols inspected or no-change rationale | Pending/Reviewed-clean/Fixed-verified/Blocked/Deferred | Real logic changes or reason not changed | Specific test, check or remaining risk |

Do not mark a file reviewed because Ruff or the test suite touched it. Group simple related files only when the group has actually been inspected. A whole-codebase audit is incomplete while relevant areas are pending, unreviewed, blocked, or have unresolved required changes. Report partial progress truthfully and resume from the ledger. For very large repositories use bounded batches and checkpoints, never silently narrow scope.

## Final evidence

Report scope coverage (reviewed/changed/clean/blocked counts with actual denominators where measured), concrete semantic changes and representative before/after behavior, separate mechanical hygiene, final-state check results, remaining findings, and risks. A test pass alone proves neither audit completeness nor that code was simplified. A formatter-only diff or lint run is never semantic-refactor completion; if investigation found no beneficial semantic changes, explain the evidence instead of manufacturing edits. Don't claim a whole repo is perfect or production-ready. Only publish changes when explicitly requested or authorized by applicable repository workflow.
