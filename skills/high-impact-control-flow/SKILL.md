---
name: high-impact-control-flow
description: "Simplify if/else, guard clauses, boolean predicates, dispatch tables, validation order, patch fields and state transitions in Python, JavaScript, TypeScript or similar code. Use for local behavior-preserving rewrites or explicit rule changes. Not for repo-wide cleanup (use high-impact-codebase-refactor)."
---

# High-Impact Control Flow

## First decision
For a snippet, return the smallest readable rewrite and the cases that could change. For a code edit, inspect callers first. Keep two clear branches when a table adds indirection. See [Branch equivalence and policy conflicts](references/decision-guide.md) for edge cases and worked examples.

## Think it through
Do this quietly before acting. Scale it to the task: seconds for a one-line fix, real effort for a costly or hard-to-reverse choice. Show the conclusion and its reason, not the steps.

1. **Real problem.** Work out what the person needs to be true when you finish, and why now. If the request is a proposed fix, check it against the cause.
2. **Evidence.** Look at the real function, its callers and its tests before forming a view. Know which parts you saw and which you assume.
3. **Paths.** Consider different kinds of answer, including doing nothing, removing something or reusing what exists. For an obvious small task, skip this.
4. **Shortest complete path.** Take the one with the fewest moving parts that fully solves the problem, including its failure cases. Short never means dropping a check that protects people, money or data.
5. **Prove it.** Try to break your own answer, then check it against step 1. If the evidence disagrees, change the answer.

**What the request may hide:** A tangle of branches often means one missing concept: an unnamed state, a value that should have been normalised earlier, or two policies mixed together.

**Shortest path here:** Remove impossible cases, normalise once at the edge, return early, then name what is left. Stop when it reads plainly; a table or class must earn its place.

Pass all three levels before you finish. Raise only what changes the result; do not widen the scope on your own.

- **Junior, is it right?** Every branch is reachable, named clearly and tested, including empty, zero and null.
- **Senior, will it hold?** Error order, falsy values, side effects inside conditions, and branches that look alike but carry different policy.
- **Staff, is it the right thing?** Should this decision be made here at all? Would a better state model or data type make most of the branches disappear?

## Bring in support
This skill leads and owns the result. Call a supporting skill only when its condition is true; most small tasks need none.

| Support | Call it when |
|---|---|
| `high-impact-backend` | Branches guard access, transactions or stored state |
| `high-impact-quality` | Equivalence needs a truth table or regression suite |
| `high-impact-codebase-refactor` | The same rule repeats across many modules |

Load it by name with your skill tool, or read `../<skill-name>/SKILL.md`. Give it one specific question and what you already know, use its answer, then return here. If the main problem turns out to belong to it, say so and let it lead. A supporting skill does not call the lead back or start its own chain. If another installed skill fits a specific tool or file type better, use that; if a skill is missing, continue with the rules here.

## Working rules
Reduce underlying complexity, not line count. Trace the owning contract, callers, authorization, validation order, state mutation and side effects before editing. Choose the smallest behavior-preserving transformation; keep exact required errors, null/falsy behavior and safety checks. Use the parent high-impact-coding skill's shared conditional-refactoring.md (CF-001–032), examples.md, and Python standards reference if available; these are optional deeper catalogs, not required to use this skill.

## Pattern selection

| Symptom | Start with |
|---|---|
| String aliases, equality chains | dictionary/set, canonical normalization |
| Nested invalid paths | guard clauses, hoist truly shared validation |
| Complex permissions | named positive predicates, set intersections; test role combinations |
| Repeated simple fields | schema normalization, explicit allowlist, typed update loop when justified |
| Decision to result | lookup/decision table |
| Source-state dependent transition | validated transition table with domain guards |
| Independent behavior variants | direct branch, dispatch map, then composition/Strategy only if substantial |
| Repeated value/lookup | local binding, walrus where clearer |
| Optional/default fields | explicit None/missing check; or only when all falsy values mean absent |
| Filtering or aggregation | comprehension/generator, any/all, native collection operations |
| Shared domain rules | pure predicate/function at owning boundary, not new wrappers |
| Unreachable cases | prove with control-flow and caller evidence before removing |
| Redundant derived data | one authoritative representation; migrate deliberately if persisted |
| Nested try/except | narrow exception handling or context manager, not swallowed errors |

Preserve SQLAlchemy dirty tracking, shallow/deep merge semantics, omission vs explicit null and defaults, zero/false/empty collections, exact exception precedence, tenant/object authorization, transaction and lock ordering, cancellation and idempotency. Never mass-assign sensitive fields. Do not unify policies across endpoints based only on similar syntax. Do not eagerly evaluate branch-specific queries or effects in a table. Avoid nested ternaries, unnecessary decorators/classes, reflection, catch-all generic validators, or rule engines where ordinary Python suffices.

## Execute and prove

Locate hotspots from actual code; measure branch/nesting counts only as diagnostics. Test existing behavior and error order; implement at source; remove dead paths and update real callers. Use table-driven transition/decision tests, truth tables, differential tests where appropriate and actual DB/API integration for consequential changes. Explicitly distinguish deliberate fixes from equivalence refactors. Show representative before/after with evidence and final checks; cosmetic formatting alone is not completion.
