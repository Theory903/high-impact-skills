# Conditional refactoring — CF 0000

Use for branch-heavy Python, FastAPI/Pydantic/SQLAlchemy services and other languages' equivalent constructs. CF IDs are local pattern selectors, not severity or prevalence rankings. Choose the simplest applicable pattern, not all patterns.

## Contents

- [Workflow and measurement](#workflow-and-measurement)
- [Problem-to-pattern catalog](#problem-to-pattern-catalog)
- [Python/backend examples](#pythonbackend-examples)
- [When to retain a branch](#when-to-retain-a-branch)
- [Regression matrix](#regression-matrix)

## Workflow and measurement

1. Trace route → schema → permission and object scope → domain rule → repository/transaction → effects → response. Read callers, tests and existing shared rules. Record expected outputs, exact meaningful errors, order of validation, state transitions, effects, and boundary behavior.
2. Locate top-complexity methods; identify repeated value selection, predicate, validation, data mutation, state transition or effect. Per-function branch count, nesting depth, cyclomatic/cognitive complexity (existing lint tooling), duplication, and LOC are diagnostic signals, not targets. Python AST counts must distinguish statement `If` (including elif), conditional expression `IfExp`, match cases, loops and boolean operators. Don't call raw if count a complexity score.
3. Apply the cheapest sufficient transformation: native expression or guard → table/set → named pure predicate/validation → typed schema/domain function → explicit workflow/strategy only when warranted. Remove unreachable branches only after proving earlier checks and caller assumptions. Consolidate repeated knowledge at its owner, not coincidentally similar code.
4. Keep mutation, I/O, locks, transaction ownership, task creation, audit, authorization and exceptions explicit. Reduce nested control flow without changing short-circuiting, precedence, error contracts, update semantics or operation order. Separate approved semantic fixes from behavior-preserving cleanup and test them independently.
5. Capture behavior tests before/after; compare success, failure, data changes, side effects, query count, authorization and concurrency where relevant. Report actual measurements and checks, not invented percentage improvements. Stop when the code is clear and complete; never golf code.

## Problem-to-pattern catalog

| ID / signal | Preferred approach | Boundary / proof |
|---|---|---|
| CF-001 Long equality chain → value | Dictionary lookup, alias map | Preserve normalize/default/unknown behavior; test mixed case and whitespace |
| CF-002 Membership chains | Set/frozenset membership and intersection | Preserve normalization and scope; test multiple roles |
| CF-003 Nested failure checks | Guard clauses / early return / raise | Preserve precedence and avoid premature mutation |
| CF-004 Common branches repeat validation | Hoist common invariant, branch only on variance | Verify order, errors, side effects in each path |
| CF-005 Long negative permission expression | Name positive permissions; use De Morgan carefully | Truth table incl. tenant, role, ownership, scope; preserve short-circuit |
| CF-006 Repeated conditional default | Explicit None fallback, or only if all falsy values mean absent | Check None, false, zero, empty collections/strings |
| CF-007 Simple binary value selection | Ternary or direct predicate/return | One readable expression; no nested ternaries |
| CF-008 Same lookup repeated | Local variable, walrus if helpful | No duplicate I/O or changed evaluation timing |
| CF-009 Filter/build loop | Comprehension, generator, filter/map only if clearer | Preserve order, duplicates, laziness and side effects |
| CF-010 Multi-item boolean chain | any/all over generator, set predicates | Short-circuit and empty iterable behavior |
| CF-011 Redundant presence checks | dict.get with appropriate default, explicit membership if presence matters | Missing vs null vs falsy vs empty; default is eagerly evaluated |
| CF-012 Repeated trivial PATCH assignments | Explicit field assignments for few; schema allowlist + update loop for many | Distinguish omitted/null/default; never mass-assign privileged fields |
| CF-013 Repeated clean-and-copy | Typed field normalization; small explicit mapping / comprehension | Preserve precedence, empty/zero, compatibility |
| CF-014 Common dictionary mutations | Single merge/update at owner | Distinguish replacement vs shallow merge vs deep merge; ORM dirty tracking |
| CF-015 Repeated derived fields | Canonical invariant or derived value | Preserve stored compatibility, serializers and migration if removing duplicate |
| CF-016 Reused validation checks | Shared domain validation or boundary helper | Error type/status/code/order; no generic validator framework |
| CF-017 Repeated input format checks | Pydantic field/model validators, constrained types | Keep DB/permission checks out; preserve aggregated validation and error shape |
| CF-018 Magic strings / aliases | Enums/Literal + boundary normalization, typed DTO | Cover every supported state; unknown legacy strings and serialization |
| CF-019 Decision selects result/status | Typed decision table | Validate key first, preserve unknown handling; table-driven tests |
| CF-020 State-dependent decision | Explicit transition table plus domain guards | Allowed/denied pairs, terminal states, locking/retry/idempotency |
| CF-021 Different functions by key | Function dispatch map or match/case | No invocation until selected, compatible signatures, explicit default |
| CF-022 Different structured input shapes | match/case or tagged union | Exhaustive/default case, distinguish capture vs literal, runtime version |
| CF-023 Different substantial implementations | Strategy via composition (callables first), adapter for differing boundary contracts | Genuine variation, substitutable contracts; no class per simple branch |
| CF-024 Reused adaptable complex predicates | Named pure functions; specification/composition if many combinations genuinely recur | Keep policy independent of side effects, avoid DSL/rule engine by default |
| CF-025 Independent ordered stages | Direct sequence; pipeline/chain/command only when behavior needs extension/ordering | Preserve first-error vs all-errors, effects and cancellation |
| CF-026 DB conditions repeated | Scoped query predicates/repository policy | Bound params, tenant + auth filter before pagination, null & SQL semantics |
| CF-027 Exception-based optional handling | Narrow try/except or context manager | Never suppress unexpected failures or effects; handle conversion separately from I/O |
| CF-028 Dead/overlapping/redundant condition | Prove via control flow then remove or consolidate | Test equivalence; do not assume unreachable from one caller |
| CF-029 Massive role/status/service branching | Separate policy, workflow, persistence, serialization at existing boundaries | Keep orchestration explicit, avoid pass-through wrappers and invented modules |
| CF-030 Async side effects hidden behind branches | Explicit awaited operation after checks; use transaction/locking policy | No eager dispatch, race, duplicate side effects, or unawaited coroutine |
| CF-031 Boolean policy differs between endpoints | Canonical predicate or deliberately distinct policy | Compare role/scope/error matrices; never unify merely on similar syntax |
| CF-032 Many conditional flags / impossible combinations | Enum, discriminated union or validated value object | Define valid combinations and migration, not arbitrary booleans |

## Python/backend examples

Examples are patterns, not universal drop-in changes. Prefer explicit precise domain types and repository conventions.

### Lookup vs branching (CF-001, CF-018)

```python
ALIASES = {"open": "live", "active": "live", "paused": "hold"}
CANONICAL = frozenset({"live", "draft", "hold"})

def normalize_status(raw: str | None, *, default: str = "draft") -> tuple[str, str]:
    value = (raw or default).strip() or default
    lower = value.lower()
    status = ALIASES.get(lower, lower)
    return (status, status) if status in CANONICAL else (value, lower)
```

Do not discard original display text for unknown values if the contract preserves it. Use immutable-by-convention module constants. Expected hash lookup is O(1) on ordinary keys; not a guaranteed performance win over tiny branches.

### Guards and policy (CF-003–005, CF-016, CF-031)

```python
can_reassign = scope == "all" or is_assigned_manager or is_director

if changing_leadership and not can_reassign:
    raise ForbiddenError("Only an assigned manager or director may reassign.")
```

Authorization requires caller scope plus tenant and object-level access established independently. If missing objects and inaccessible objects originally return the same error, keep that behavior. Keep verified distinct policies for list/detail/create/update/delegate. Normalize roles once at a suitable boundary; do not collapse real DB roles into lossy display roles. Reuse computed booleans only if their context and timing are equivalent. Hoist identical common validation from urgent/standard branches only if it runs in the same order with identical result and effects.

### Optional values (CF-006–011)

```python
# When zero is a valid value, fall back on None only.
minimum = primary if primary is not None else fallback

# When blanks intentionally mean missing.
label = (raw_label or "").strip() or "Untitled"

# Avoid duplicate calls.
if account_id := assigned_account_id(job):
    account_ids.add(account_id)
```

Do not interchange truthiness and nullability. `dict.get(key, expensive())` evaluates the default even when the key exists; `or expensive()` evaluates lazily but changes behavior for falsy values. Use explicit `if` when necessary. `all([])` is true, `any([])` false. Use generators when short-circuit matters; avoid side effects in comprehensions. Do not replace sequential guards with a list/dict of eagerly evaluated functions or queries.

### Partial update (CF-012–017)

```python
# For a model whose contract intentionally ignores explicit nulls.
PATCHABLE = frozenset({"title", "description", "positions"})
updates = body.model_dump(
    include=PATCHABLE, exclude_unset=True, exclude_none=True,
)
for key, value in updates.items():
    setattr(row, key, value)
```

Use the project's Pydantic generation/version. If null clears a field, omit exclude_none; an omitted field must not reset a stored value. Explicit default, empty list, false and zero can be valid updates. Confirm serialized values are compatible with ORM attributes (e.g., UUID, datetime, enums, nested models); use direct typed assignments when they are clearer or preserve stronger typing. Avoid broad dynamic reflection and server-owned, relationship, identity, status, role, tenant or privilege fields. Business-sensitive fields must go through their own validated methods; validate all required checks before mutating where practical. For mutable ORM JSON, assign a new appropriate mapping or use the repository's tracked mutable type, not invisible nested in-place changes.

When a legacy contract requires duplicate JSON fields, normalize once and update the two intentional projections. Remove duplicate persisted fields only with a compatibility/migration plan. Keep schema validators pure and request-local; do not move asynchronous data access or authorization into field validators.

### Decision vs transition vs dispatch (CF-019–022)

```python
INTAKE = frozenset({"live", "open", "unassigned"})
ALLOWED_STATES = {
    "approve": INTAKE,
    "reject": INTAKE,
    "reopen": frozenset({"lost", "rejected"}),
}
NEXT_STATUS = {
    "approve": "assigned",
    "reject": "lost",
    "reopen": "live",
}

if decision not in ALLOWED_STATES:
    raise InvalidRequestError("Unknown decision")
if current_state not in ALLOWED_STATES[decision]:
    raise ConflictError("Invalid transition")
# Additional permission, assignment, concurrency and reason checks remain.
target_status = NEXT_STATUS[decision]
```

Keep one authoritative representation if tables can drift, e.g. a map to a small typed transition descriptor containing allowed states and target. A result map is not a state machine unless the source state and invariant are also checked. For behavior selection map keys to callables, not evaluated calls. Dispatch with compatible signatures and explicit default/error; await only the chosen async handler. Use direct branches for two simple actions and match for genuine shape matching, not just modern syntax. Keep checked source state and effects within the appropriate transaction/row lock.

### Service refactoring (CF-025, CF-029–031)

Retain direct business orchestration: authorize → load scoped entity/lock at the correct point → validate transition → mutate → execute or durably schedule effects → flush/commit per existing transaction owner → serialize. Preserve idempotent early returns at their correct position. Extract only cohesive decisions or effects; avoid `_validate_everything`, `_execute_everything`, or one-use wrappers that hide the actual process. Do not move ORM access into pure predicates, create classes for stateless mappings, or merge endpoints' different access/error policies without confirmation.

## When to retain a branch

- Explicit conditional protects permission, database mutation, workflow transition, exception precedence or execution of an expensive/async operation.
- A one-off binary operation with one short clear branch is easier than a table, lambda, class, decorator, reflection or generic rule engine.
- Dependent decisions need intermediate values or ordered side effects; forcing them into boolean expressions obscures correctness.
- A dictionary of evaluated expressions would trigger both paths; no eager coroutine construction, duplicate queries or hidden effects.
- A refactor would introduce casts, suppress exceptions, change null/omission semantics, or remove necessary tests. Reject it.
- A shorter inline expression creates dense nesting. Prefer readable named variables, a guard or a small pure function over code golf.

## Regression matrix

| Dimension | Cases to verify |
|---|---|
| Values | None, missing, false, 0, empty strings/collections, boundary values, invalid type, unexpected aliases |
| Selection | Every table entry, unknown key, mixed case, whitespace, previously unreachable branch, explicit defaults |
| Patch | Omitted/null/unchanged/explicit default, empty clear, field allowlist, server-owned input rejected/ignored as specified, JSON dirty tracking |
| RBAC | Allowed and denied roles, multiple roles, actual role vs display alias, scope, assigned owner, unrelated user, cross-tenant, missing object, trusted caller boundary |
| Workflow | Every permitted/denied state-event pair, terminal states, mandatory notes/assignments, normal/urgent, duplicate and concurrent execution |
| Errors | Same type/status/message/code/param and first-error order or aggregate semantics; no suppressed unexpected errors |
| Effects | Query counts, await count, write order, audit/history, notifications/tasks/clocks, lock ordering, rollback, idempotency |
| Quality | Existing lint/type/test/build/contract checks, representative integration across route/service/DB; report not-run checks |

For nontrivial pure rules, table-driven pytest parameterization and differential tests over representative old/new inputs are cheap. Property-based tests are useful if the project already supports them or the invariant merits the dependency. Do not use old behavior as proof of correctness if it is a known bug; document intentional changed behavior and assert the intended invariant. Distinguish static metrics from actual benchmark and integration evidence.
