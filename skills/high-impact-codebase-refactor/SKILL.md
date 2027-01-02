---
name: high-impact-codebase-refactor
description: Restructure existing code without changing behaviour — whole-repository or multi-module audits and refactors that remove duplication across services, dead paths, pass-through layers, and technical debt, with scope reconciliation so coverage is provable. Use for "clean up the codebase", DRY/KISS/SOLID/YAGNI sweeps, and structural faults where bugs keep returning. Not for a behaviour-changing feature or bug fix, use high-impact-coding or high-impact-backend; not for one tangled function or branch, use high-impact-control-flow; not for choosing new architecture boundaries, use high-impact-system-design.
---

# High-Impact Codebase Refactor

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · [anti-rework](../../shared/anti-rework.md) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md). Neighbours: [coding](../high-impact-coding/SKILL.md) · [control-flow](../high-impact-control-flow/SKILL.md) · [backend](../high-impact-backend/SKILL.md) · [lazy-smart](../high-impact-lazy-smart/SKILL.md).

## First decision

Audit or edits? State which, and the exact scope, before touching anything: audit reports findings and changes nothing; refactor changes structure while behaviour — including error order, stored data, and quirks someone depends on — stays put. "Clean up the code" usually means changes are slow or bugs keep returning; find the rule living in five places or the module everyone fears. A whole-codebase request is an execution contract over authored modules, not the last edited file or a formatter run.

## Working rules

### Non-negotiable bar

- **Read the code.** Lint, type, and test runs are the floor and the last step, never the audit. Read every authored function in scope with its callers. "Baseline-verified" or "passed the linter" means not reviewed.
- **Finish the scope.** No completion claim while any in-scope module is unread. Stopping early means saying "incomplete", listing unread modules, and resuming from the ledger.
- **Hunt real problems** in every module: business gaps, broken logic, TODOs/stubs, duplicated rules, bloat, bad names, dead paths, pass-through layers, type/validation gaps, query amplification, duplicated effects, missing tests.
- **Smallest code wins.** Delete first, then merge duplicates into the existing owner, then simplify what remains: delete → reuse → standard library/framework → new code. No new layer, class, or option without a present need.
- **Name for meaning** in business terms, per repository and language conventions.

### Execution protocol

1. **Scope and baseline.** Inspect project instructions, tracked tree, module map, entry points, interfaces, dependencies, test tooling, existing user edits. Define included/excluded paths explicitly (generated/vendor code, dependency caches, immutable historical migrations excluded; migrations/config/tests included when they affect the runtime contract — never rewrite applied migration history). Capture reproducible baseline checks, or document why unavailable.
2. **Inventory and classify.** Enumerate every in-scope module; inspect routes, services, models, schemas, jobs, repositories, integrations, workers, UI in scope. Grep/AST/lint/complexity tools are leads, not diagnosis. Read candidate functions and callers; mark clean areas reviewed/no justified change — clean modules get evidence, not needless edits.
3. **Prioritize by impact.** Correctness and integrity first, then maintainability, then performance evidence, then cosmetics. Per finding: path/symbol, invariant, impact, chosen pattern, compatibility constraints, verification. Confirmed defects separate from suspicions; never change uncertain permissions, workflows, or public contracts blindly. Starting-point threshold: a duplicated rule in 3+ places or one copy already diverged is a merge candidate; two identical copies with different owners may be deliberate — check before merging.
4. **Execute in batches.** Each batch leaves the code working: regression tests first where feasible, implement at the authoritative owner, remove superseded paths, update callers, retain user edits, run focused tests. Continue to the next eligible finding without asking the user to pick it; ask only on consequential ambiguity/approval and keep doing independent safe work. Never ignore rules merely to claim lint-clean.
5. **Reconcile coverage.** Audit the complete final diff against the inventory. Re-scan for residual duplicated rules, unreachable logic, stale references, unused abstractions. Separate semantic changes from lint/format in the report.
6. **Verify final state.** Repository lint, formatter check, type-check, build, affected suites/integration on the final working tree — not an earlier revision. Compare with baseline; name failures, skips, unavailable dependencies, pre-existing issues. No weakened checks or global ignores to claim clean; narrow exceptions only, justified.

### Completion ledger

Track scope in task state or a repository-approved planning file; no auxiliary files left in source for reporting.

| Area or file group | Reviewed evidence | Status | Finding/change | Verification/blocker |
|---|---|---|---|---|
| Actual scoped path | Symbols inspected or no-change rationale | Pending/Reviewed-clean/Fixed-verified/Blocked/Deferred | Real logic changes or reason not changed | Specific test, check, or remaining risk |

A file is not reviewed because the linter or test suite touched it. Group files only when the group was actually inspected. Very large repositories: bounded batches with checkpoints, never silently narrowed scope. Do not end an implementation request with a menu of next steps; continue within scope unless blocked.

### The three-level bar

- **Junior, is it right?** Every function in scope read; names clear; dead code gone; behaviour unchanged and tested.
- **Senior, will it hold?** Hidden callers, differences between near-identical copies, error order, data already stored, the "bug" someone depends on.
- **Staff, is it the right thing?** Which few changes remove most future cost? Which boundary is wrong? What stays untouched because it is stable and rarely touched?

### Failure modes

- **Formatter-as-refactor:** a format/lint diff reported as semantic cleanup. Counter: report mechanical hygiene separately; if no beneficial semantic change exists, show that evidence instead of manufacturing edits.
- **False duplication merge:** near-identical copies with different policy (e.g. per-tenant access rules) unified for DRY, silently changing behaviour. Counter: diff the copies' semantics and callers before merging; similar syntax is not the same rule.
- **Silent scope shrink:** hard modules skipped, completion claimed on the easy 80%. Counter: ledger with denominators; pending areas named.
- **Behaviour drift:** "cleanup" fixes a quirk a client depends on. Counter: deliberate fixes listed separately from equivalence refactors, each with approval where it changes contracts.
- **Big-bang batch:** one giant diff nobody can review or roll back. Counter: small working batches, each verified.

## Worked example

Input: "The discount rule is copy-pasted in checkout, invoicing, and the admin panel and they disagree — clean it up."
Decision: duplication across services with diverged copies → refactor leads; backend supports on transaction/invoice effects, quality on equivalence proof. Inventory all copies and callers first; establish which behaviour is canonical (evidence: tests, stored invoices, product rule) — divergence means at least one copy is a bug, and fixing it is a behaviour change needing explicit sign-off, not a silent refactor.
Bad: pick the checkout copy, delete the others, ship; invoicing totals change for existing orders with no record of why.
Good: ledger per copy (callers, differences, stored-data effects), canonical rule extracted to the existing owner, callers migrated in batches, table-driven equivalence tests per copy, the one deliberate behaviour fix separated and approved, final diff reconciled against inventory.
Output shape: coverage counts (reviewed/changed/clean/blocked with denominators) → per-copy findings → semantic changes vs mechanical hygiene → deliberate fixes → final-state checks vs baseline → remaining findings/risks.

## Gates

- Approval before: any deliberate behaviour change found mid-refactor, public contract change, deleting code with possible external callers, publishing/deploying (never inferred from a refactor instruction).
- No batch merges without focused tests or a stated reason none can exist; no completion claim with pending ledger rows.

## Verification

- Final-tree lint/format/type/build/affected suites vs baseline, results named including pre-existing failures.
- Re-scan proves the duplicated rule now lives once; stale references and unused abstractions gone.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-control-flow | A hotspot is branching or state logic |
| high-impact-backend | A finding touches queries, transactions, or access rules |
| high-impact-frontend | A finding touches UI modules |
| high-impact-system-design | A boundary or data structure is wrong, not just messy |
| high-impact-quality | A batch needs tests before or proof after |
| high-impact-lazy-smart | The fix is a reusable template/component, not another copy |

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md). Official first: refactoring.com catalog (Martin Fowler's online refactoring catalog) — named move + mechanics for a chosen transformation; the stack's migration/deprecation guides — what must change for a version bump; semver.org — whether a public-API change is breaking. Books: Martin Fowler, *Refactoring* (2018) — small behaviour-preserving steps; Michael Feathers, *Working Effectively with Legacy Code* (2004) — seams and characterization tests when no safety net exists; Adam Tornhill, *Software Design X-Rays* (2018) — prioritising by churn × complexity hotspots, not smell counts; Scott W. Ambler & Pramod J. Sadalage, *Refactoring Databases* (2006) — schema change without breaking deployed code. Papers: Parnas (1972, *Communications of the ACM*) — whether the boundary itself is wrong; Thomas J. McCabe, "A Complexity Measure" (*IEEE Transactions on Software Engineering*, 1976) — a triage signal, never a target.

## Top 1% vs average

Average renames, reformats, chases coverage, or proposes a rewrite. Top 1% puts characterization tests around behaviour first (Feathers), spends effort only where churn meets complexity (Tornhill), moves in named, reversible steps (Fowler), and reports coverage with denominators — reviewed/changed/clean/blocked. It deletes code and duplicate rules; a refactor that only rearranges is unfinished.

## Output format

Scope coverage with denominators, concrete semantic changes with representative before/after, mechanical hygiene separately, deliberate behaviour fixes, final-state checks vs baseline, remaining findings, risks. Never claim a whole repo is perfect or production-ready.
