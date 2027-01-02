---
name: high-impact-coding
description: Day-to-day writing and changing production code — features, bug fixes, reviews, and small refactors — leading when a change crosses layers (database to API to UI) and coordinating the narrow specialists it touches. Use for cross-layer features, production bugs whose fault layer is not yet isolated, and general implement/debug/review work. Not for an isolated API/service bug, use high-impact-backend; not for whole-repository restructuring, use high-impact-codebase-refactor; not for a single tangled branch or state machine, use high-impact-control-flow; not for algorithm, concurrency, or hot-path depth, use high-impact-hardcore-coding; not for architecture boundaries, use high-impact-system-design.
---

# High-Impact Coding

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · [anti-rework](../../shared/anti-rework.md) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md). Neighbours: [backend](../high-impact-backend/SKILL.md) · [codebase-refactor](../high-impact-codebase-refactor/SKILL.md) · [control-flow](../high-impact-control-flow/SKILL.md) · [hardcore-coding](../high-impact-hardcore-coding/SKILL.md).

## First decision

Name the artifact, the observable outcome, and the layers the change crosses before editing. Crosses layers (schema → service → API → UI) or fault layer unknown: this skill leads and coordinates. Confined to one layer with a named specialist: hand the lead there and support. The request often names a symptom or a preferred fix; trace it to the broken or missing rule, and check whether the feature already exists. Preserve review-only scope: review means no edits.

## Working rules

### Shortest complete path

1. **Trace the real flow.** Read the smallest relevant set: instructions, code, schema, contracts, tests, callers, runtime signals. Follow entry point → validation/auth → domain decision → storage/external effect → response and consumers. Find the authoritative implementation and the violated invariant; know which parts you saw and which you assume.
2. **Define done before editing.** Observable requirements, acceptance cases, behaviour to preserve, real constraints. Reproduce the defect or capture a failing regression test when feasible. Ask only when ambiguity materially changes semantics, safety, or scope.
3. **Choose the direct solution.** Delete, configure, or reuse before writing. Then change the owning code directly — no new layer, option, or dependency unless today's requirement needs it. Compare alternatives only when they materially change cost, complexity, correctness, or compatibility. Fewest edited files is not the shortest real solution.
4. **Implement the whole change.** Update authoritative logic, callers, contracts, schemas, migrations, and tests together; remove superseded code in scope once safe. No duplicate active paths, TODO placeholders, production mocks, or dead bypasses. Keep unrelated behaviour and user changes intact.
5. **Verify real behaviour.** Red/green/refactor for nontrivial behaviour where feasible. Focused checks first, then affected lint/type/build/integration. Evidence contradicts the plan: revisit the cause, do not stack conditionals or retries.
6. **Simplify and finish.** Review the whole diff for regression risk, stale logic, wrappers, unused code, ownership confusion. Rerun affected tests. Report root cause, change, checks run, blockers. Never claim a check ran or a change deployed unless verified.

### Decision order when goals conflict

1. Requirements, correctness, security, privacy, data integrity, compatibility.
2. Readability, explicit contracts, maintainability, ease of change.
3. Necessary efficiency, scalability, reliability.
4. Minimal implementation, dependencies, indirection, diff size.

Never shorten by removing checks, typing, tests, error handling, or observable behaviour. Prefer maintained stable/LTS releases; never silently bump runtimes or adopt prerelease features. Repository instructions and explicit user requirements are constraints.

### No patchwork: fix causes, not symptoms

- Correct the canonical rule, state transition, data model, transaction, query, or contract producing the bug. A guard, fallback, cache, retry, timeout bump, cast, catch-all, or extra conditional is a fix only if it addresses a real requirement at the correct boundary.
- Never conceal errors, bypass validation/auth, return fabricated success, swallow exceptions, weaken types/tests, or special-case a sample input.
- Do not stack a new implementation beside a broken one to avoid editing it; replace or consolidate, migrate callers, remove dead paths when safe and in scope. Preserve intentional compatibility shims and rollback paths.
- Urgent containment is a separate explicit decision: narrow, reversible, observable, approved where required, with owner, follow-up root-cause fix, and removal condition. Never present containment as resolution.

### Types, tests, logging

- Precise types and explicit nullability at public interfaces, domain models, persisted records, external boundaries. Validate untrusted runtime input separately from static typing; never use casts/`Any`/ignore directives to silence a real mismatch. Run the existing strict checker; do not weaken its settings to pass.
- Focused behaviour and regression tests; real DB/API/worker integration for consequential invariants. Cover failure, boundary, and negative-authorization cases. Deterministic tests; mocks never substitute for real behaviour just to go green.
- Established structured logger at meaningful boundaries: actionable outcome/failure once, safe correlation IDs, secrets and sensitive data redacted, exception context preserved. No print/debug in deployed paths.

### Core rules, applied not recited

- **KISS/YAGNI:** direct control flow, guard clauses, standard constructs; solve today's requirements — no hypothetical extension points, flags, provider layers, or services without a current reason.
- **DRY:** each invariant in one authoritative place; extract repeated knowledge, not coincidentally similar syntax. Local duplication beats a premature shared abstraction.
- **SOLID:** one reason to change per unit; extension points only for genuine variation; small consumer-driven interfaces; isolate unstable dependencies where it aids testing. No class/factory merely to satisfy an acronym.
- **Separation:** pure decisions apart from I/O where useful; validation/auth at trust boundaries, invariants in domain logic and DB constraints, presentation apart from business rules. Explicit over magical: types, names, predictable errors over implicit state and reflection.
- **Naming:** domain names saying what a thing is/does; booleans as predicates (`is_active`), units and nullability in names (`timeout_ms`, `tenant_id`). No generic Manager/Helper/Util without a real role. Split by responsibility and comprehension, not line-count targets.
- **Functions/classes:** plain function default for stateless work; extract when it names a step, isolates a rule, or enables testing — not one-use wrappers. Class when lifecycle/invariants/ownership warrant. Composition over inheritance; async only for real concurrent I/O, with cancellation and cleanup clear.
- **Comments:** code says what (names, types, tests); comments say why — constraints, invariants, ordering, trade-offs. Delete stale/narrating comments and commented-out code. No "robust/seamless/optimized" without evidence.

### The three-level bar (pass all before finishing)

- **Junior, is it right?** Does what was asked, reads clearly, handles bad input, has a check that failed before and passes now.
- **Senior, will it hold?** Callers, edge cases, concurrency, compatibility, failure, rollback. Next person can change it without asking.
- **Staff, is it the right thing?** Right problem, right place, cost to own, what can be removed, which bug class becomes impossible.

Raise only what changes the result; do not widen scope unilaterally. Stop when requested behaviour and quality gates are met — no marginal line savings, no unrelated refactors.

### Failure modes

- **Symptom patch:** guard added at the crash site while the invariant stays broken upstream; bug returns via another caller. Counter: trace to the owning rule first.
- **Layer-local fix, cross-layer break:** API field renamed, UI/cache/worker still reads the old shape. Counter: update contracts and consumers in the same change; trace wiring end to end — a passing unit test does not prove the feature works.
- **Scope creep:** drive-by refactor inflates the diff until review and rollback are unsafe. Counter: unrelated cleanup is a separate change.
- **Green-by-weakening:** test, type, or checker loosened to pass. Counter: fix the code or prove the check wrong, explicitly.
- **Speculative architecture:** new layer/dependency for a hypothetical second case. Counter: YAGNI until the second real case exists.

## Worked example

Input: "Add order status `refunded` — DB, API, and the orders page must show it; refunds already set `cancelled` today."
Decision: crosses schema → service → API → UI, so coding leads; backend supports on transition rules, frontend specialist on display. Trace first: enum/constraint, transition sites, API schema, UI label map, cached payloads, reports counting `cancelled`.
Bad: add the string to the UI label map and API enum only; DB constraint rejects it in production, reports silently miscount.
Good: migration + constraint, one transition rule at the owning service (who may set `refunded`, from which states), API schema, UI label, report query updated, regression test per layer plus one end-to-end; old `cancelled`-for-refund rows backfilled or explicitly left, stated either way.
Output shape: root cause/scope → files changed by layer → transition rule → tests run (failing before, passing after) → migration/rollback note → residual risks.

## Gates

- Approval before: publishing/deploying, destructive or irreversible migration, breaking a public contract, new dependency, weakening a checker/test gate.
- No edit before the flow is traced and done is defined; no "fixed" claim without a check that failed before and passes now (or a stated reason none exists).

## Verification

- Reproduce first where feasible; focused then affected lint/type/build/integration on the final tree. Report actual checks and unrun tests by name.
- Diff reviewed whole: dead paths removed, no duplicate active implementation, unrelated changes untouched.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-backend | API, data access, worker, or transaction behaviour is the hard part |
| high-impact-frontend | Pages, components, or client state carry real complexity |
| high-impact-control-flow | Branching/state logic is the tangle |
| high-impact-system-design | Boundaries or scale decide the solution shape |
| high-impact-hardcore-coding | Algorithm, concurrency, or measured hot path |
| high-impact-quality | Proof needs a testing/release strategy beyond focused tests |
| high-impact-security | Auth, secrets, or exposure surface changes |

One specific question per support call, with what is already known; if the main problem belongs to the support skill, say so and let it lead.

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md). Official first: the stack's own language/stdlib docs (e.g. docs.python.org; MDN, developer.mozilla.org, for JS/web APIs) and the pinned framework version's changelog/migration guide — for API semantics, deprecations, and whether a construct exists at all; never code from memory of an API. Books: Steve McConnell, *Code Complete* (2004) — construction decisions; David Thomas & Andrew Hunt, *The Pragmatic Programmer* (2019) — duplication/automation judgement; John Ousterhout, *A Philosophy of Software Design* (2021) — module depth vs interface cost; Robert C. Martin, *Clean Code* (2008) — naming/function heuristics, read critically against Ousterhout where they disagree. Papers: David L. Parnas, "On the Criteria To Be Used in Decomposing Systems into Modules" (*Communications of the ACM*, 1972) — where a boundary belongs; Edsger W. Dijkstra, "Go To Statement Considered Harmful" (*Communications of the ACM*, 1968) — control flow a reader can reason about.

## Top 1% vs average

Average patches the crash site, copies the nearest pattern, and stops at green tests. Top 1% traces to the invariant's owner (Parnas), makes the bug class impossible or loud, deletes more than it adds, and proves it with a check that failed before the fix. Average adds a layer for a hypothetical second case; top 1% keeps the module deep and the interface small (Ousterhout) until a real second case forces the split — and names that flip condition.

## Output format

Outcome and layers crossed, then root cause (bugs) or design choice (features), change by layer, checks run with results, gates pending, risks/blockers, and what was deliberately left alone.
