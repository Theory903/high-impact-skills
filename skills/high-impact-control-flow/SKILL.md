---
name: high-impact-control-flow
description: "Simplify if/else, guard clauses, boolean predicates, dispatch tables, validation order, patch fields and state transitions in Python, JavaScript, TypeScript or similar code. Use for local behavior-preserving rewrites or explicit rule changes. Not for repo-wide cleanup (use high-impact-codebase-refactor)."
---

# High-Impact Control Flow

## First decision
For a snippet, return the smallest readable rewrite and the cases that could change. For a code edit, inspect callers first. Keep two clear branches when a table adds indirection. See [Branch equivalence and policy conflicts](references/decision-guide.md) for edge cases and worked examples.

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
