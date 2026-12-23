---
name: high-impact-codebase-refactor
description: "Audit or refactor an entire repository, multiple packages or all modules for duplication, semantic defects, unnecessary layers and technical debt. Use for whole-codebase DRY, KISS, SOLID and YAGNI work, including scope reconciliation. Not for one function or branch (use high-impact-control-flow); reviewing a single diff (use high-impact-quality)."
---

# High-Impact Codebase Refactor

## First decision
Distinguish an audit from requested edits. For Git projects optionally run the read-only [scope inventory](scripts/scope_inventory.py) to establish the starting file list. Track findings separately from paths. See [Scope reconciliation and safe batching](references/decision-guide.md) for edge cases and worked examples.

Treat the requested scope as an execution contract. A whole-codebase request means cover the codebase's authored modules and applicable tests/config, not just the last edited file or a formatter run. Review all scoped code, but modify only justified findings. Do not turn an implementation request into a menu of future offers. Never infer authorization to publish or deploy from an instruction to refactor; honor repository instructions and user scope.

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
