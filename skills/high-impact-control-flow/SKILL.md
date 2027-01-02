---
name: high-impact-control-flow
description: Untangle branching, state, and execution paths — if/else chains, guard clauses, boolean predicates, dispatch and transition tables, validation order, patch-field updates, and RBAC/state rules in Python, JavaScript, TypeScript, or similar code. Use for local behaviour-preserving rewrites of tangled conditionals, or explicit rule changes inside them; usually support to a lead, occasionally lead for a single function. Not for repo-wide cleanup or duplicated rules across modules, use high-impact-codebase-refactor; not for algorithm, concurrency, or hot-path correctness, use high-impact-hardcore-coding; not for designing the API, access policy, or transaction the branches guard, use high-impact-backend.
---

# High-Impact Control Flow

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · [anti-rework](../../shared/anti-rework.md) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md). Neighbours: [codebase-refactor](../high-impact-codebase-refactor/SKILL.md) · [hardcore-coding](../high-impact-hardcore-coding/SKILL.md) · [backend](../high-impact-backend/SKILL.md) · [coding](../high-impact-coding/SKILL.md).

## First decision

Snippet or code edit? Snippet: smallest readable rewrite plus the cases that could change. Edit: inspect callers, authorization, validation order, state mutation, and side effects before touching a branch. A tangle usually means one missing concept — an unnamed state, a value that should have been normalised earlier, two policies mixed together. Name that concept first; the branches often collapse on their own. Keep two clear branches when a table adds indirection: reduce underlying complexity, not line count.

## Working rules

### Shortest path

Remove impossible cases (proved, not assumed), normalise once at the edge, return early on guards, then name what is left. Stop when it reads plainly; a table, class, or dispatch map must earn its place. Starting-point threshold: nesting beyond ~3 levels or the same condition tested in 3+ places in one function justifies restructuring; below that, a rename or guard may be the whole fix.

### Pattern selection

| Symptom | Start with |
|---|---|
| String aliases, equality chains | Dictionary/set, canonical normalisation at the edge |
| Nested invalid paths | Guard clauses; hoist only truly shared validation |
| Complex permissions | Named positive predicates, set intersections; test role combinations |
| Repeated simple fields | Schema normalisation, explicit allowlist, typed update loop when justified |
| Decision to result | Lookup/decision table |
| Source-state dependent transition | Validated transition table with domain guards |
| Independent behaviour variants | Direct branch, then dispatch map, then composition/Strategy only if substantial |
| Repeated value/lookup | Local binding; walrus only where clearer |
| Optional/default fields | Explicit `None`/missing check; `or` only when every falsy value means absent |
| Filtering or aggregation | Comprehension/generator, `any`/`all`, native collection operations |
| Shared domain rule | Pure predicate/function at the owning boundary, not new wrappers |
| Unreachable cases | Prove with control-flow and caller evidence before removing |
| Redundant derived data | One authoritative representation; migrate deliberately if persisted |
| Nested try/except | Narrow exception handling or context manager, never swallowed errors |

### Equivalence is the contract

Preserve exactly, unless a change is deliberate and stated: absent/null/falsy distinctions (missing vs explicit null vs `0`/`False`/empty), ordered validation and exact error precedence and messages, tenant/object authorization, state invariants, transaction and lock ordering, idempotency, audit and effect sequencing, ORM dirty tracking, shallow/deep merge semantics, cancellation. Branches that look alike may carry different policy — never unify policies across endpoints because their syntax resembles each other. Never mass-assign sensitive fields through a generic update loop; allowlists are explicit and typed.

### Anti-patterns refused

Nested ternaries, helpers/lambdas/decorators that hide complexity instead of removing it, generic rule engines or reflection where ordinary code suffices, catch-all validators, eagerly evaluating branch-specific queries or effects while building a dispatch table, clever one-liners with hidden side effects. Complexity moved is not complexity removed: compare total behaviour and reader effort before/after, not raw lines.

### Execute and prove

1. Locate hotspots from actual code; branch/nesting counts are diagnostics, not targets or quotas.
2. Capture existing behaviour first: tests or a truth table over the inputs that matter, including empty, zero, null, and denied cases.
3. Implement at the source; remove dead paths; update real callers.
4. Prove equivalence with table-driven transition/decision tests, truth tables, or differential tests; real DB/API integration when the branches guard consequential state.
5. Separate deliberate bug fixes from equivalence refactors in the report, each named. Cosmetic formatting alone is not completion.

### The three-level bar

- **Junior, is it right?** Every branch reachable, named clearly, tested — including empty, zero, and null.
- **Senior, will it hold?** Error order, falsy values, side effects inside conditions, look-alike branches with different policy.
- **Staff, is it the right thing?** Should this decision be made here at all? Would a better state model or data type make most branches disappear?

### Failure modes

- **Falsy collapse:** `value or default` rewrites a legitimate `0`/`False`/empty into the default. Counter: explicit missing/null checks; test the falsy cases by name.
- **Error-order flip:** hoisted validation changes which error a doubly-invalid request gets, breaking clients and tests downstream. Counter: truth table includes multi-fault inputs; preserve precedence.
- **Policy merge:** two endpoints' similar checks unified, one tenant rule silently loosened. Counter: diff semantics, not syntax; backend support when access is guarded.
- **Eager table:** dispatch dict evaluates every branch's query/effect at construction. Counter: store callables or keep branches; check side effects.
- **Indirection theatre:** 40-line if/else becomes a 40-line table plus a framework. Counter: keep two clear branches; measure reader effort, not lines.

## Worked example

Input: a 60-line `update_order` with nested ifs patching `status`, `discount`, `note`; `discount=0` requests are ignored and cancelled orders can be re-shipped.
Decision: local branch/state tangle → control-flow leads, backend supports because transitions guard stored state. First capture behaviour: truth table over (current status × requested status × discount missing/0/positive). The tangle hides two concepts: an unnamed transition policy and missing-vs-zero conflation.
Bad: rewrite as a dispatch table keyed by status with `discount or existing`, preserving the zero bug and evaluating notification sends eagerly.
Good: explicit transition table (`pending→paid→shipped`, `cancelled` terminal) with domain guards, allowlisted typed patch fields, `discount is not None` check, guard clauses for invalid transitions with the original error order; the re-ship fix reported as a deliberate behaviour change, not smuggled into the refactor.
Output shape: missing concept named → before/after sketch → truth-table cases (preserved vs deliberately changed) → tests run → residual risks.

## Gates

- Approval before: any deliberate behaviour change inside an equivalence refactor, loosening an authorization branch, changing error contracts clients may depend on.
- No branch removed as "unreachable" without caller/control-flow evidence; no generic update loop over sensitive fields.

## Verification

- Truth-table/table-driven tests pass for preserved cases and fail-then-pass for deliberate fixes; role combinations tested where permissions branch.
- Before/after compared on behaviour and total complexity; dead paths and stale helpers removed.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-backend | Branches guard access, transactions, or stored state |
| high-impact-quality | Equivalence needs a truth table or regression suite |
| high-impact-codebase-refactor | The same rule repeats across many modules |
| high-impact-security | A branch is an authorization or exposure decision |

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md). Official first: the language's own docs (e.g. MDN, developer.mozilla.org; docs.python.org) — exact semantics of switch/match, exceptions, generators; Stately/XState docs (stately.ai) only when that statechart library is actually chosen — transition/guard semantics. Books: Erich Gamma, Richard Helm, Ralph Johnson & John Vlissides, *Design Patterns* (1994) — State/Strategy intent and consequences; Joshua Kerievsky, *Refactoring to Patterns* (2004) — reaching a pattern from painful conditionals in small steps; Harold Abelson & Gerald Jay Sussman, *Structure and Interpretation of Computer Programs* (1996) — data-directed dispatch instead of branching on type; Steve McConnell, *Code Complete* (2004) — defensive branching and table-driven logic. Papers: Dijkstra (1968, *Communications of the ACM*) and Böhm & Jacopini (1966) — structured sequence/selection/repetition; David Harel, "Statecharts: A Visual Formalism for Complex Systems" (*Science of Computer Programming*, 1987) — nested/parallel states; McCabe (1976) — counting independent paths owed tests.

## Top 1% vs average

Average adds another `if`, flag, or boolean parameter. Top 1% names the missing concept — a state, a table, a dispatch — makes illegal states unrepresentable or transitions explicit (Harel), and proves equivalence with a truth table over preserved vs deliberately changed cases. It reports path count before/after (McCabe); fewer branches that hide the same tangle in data is not simpler.

## Output format

Missing concept, chosen pattern and why simpler forms fail, before/after, preserved-vs-changed cases, proof (tests/truth table), gates pending, risks.
