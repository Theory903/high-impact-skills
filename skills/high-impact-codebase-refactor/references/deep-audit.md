# Deep audit

Go module by module. For each, trace every entry point (route, job, event, command) to its writes and side effects, then answer every question below. Searches only find places to start reading.

## 1. Business gaps
- What states can this record be in? Is every transition guarded? Can it get stuck, skip a step or move backwards?
- Who may do this? Is role, ownership and tenant checked on every path, including bulk, export, download and background jobs?
- What happens when it runs twice, concurrently, or fails halfway? Are duplicates, partial writes and lost updates possible?
- Is every side effect (email, payment, webhook, calendar, status change) actually triggered, and only once, after commit?
- Are empty, missing, deleted, archived and expired cases handled? Money, dates and time zones correct?
- Do create, update, bulk and import paths apply the same rules?
- Does the UI, API schema, model and database constraint agree?

Where intended behavior is unknown, record the gap and ask. Do not invent policy.

## 2. Broken logic and risk
Unreachable or inverted conditions; swallowed or over-broad exceptions; missing await, transaction or rollback; N+1 queries and unbounded loads; unvalidated input, including values of the right type but the wrong range (zero, negative, too large, wrong currency or unit); secrets or personal data in logs; guards added with `getattr` or `try` that hide a real type or model error.

## 3. Unfinished work
Search for `TODO|FIXME|HACK|XXX|NotImplemented|pass$|placeholder|mock|dummy|temporary|coming soon`, then look for unmarked stubs: hard-coded returns, ignored parameters, flags nothing reads. Every hit ends as fixed, removed, or listed with the reason.

## 4. Bloat
Repeated rules and near-copy functions; wrappers that only forward; one-implementation abstractions; unused code, parameters, fields and dependencies; repeated mapping that one derived table can replace; long branches that a lookup or guard clause removes. Before deleting, check dynamic references, registrations, serialized names and external callers.

## 5. Names
Vague (`data`, `info`, `handle`, `process`, `manager`, `utils`, `tmp`), misleading, inconsistent for one concept, or wrong case convention. Booleans read as questions (`is_`, `has_`, `can_`); functions start with a verb. Do not rename public API fields, database columns, event names or config keys without a compatibility plan.

## Finding format
`path:line` | category | what goes wrong, with a concrete input or state | severity (critical, high, medium, low) | shortest fix | how it is verified

Fix in severity order. A behavior fix needs a test that fails before it and passes after it. Report confirmed defects, suspicions and open policy questions separately.

## Done means
Every module has a row saying which functions were read and what was found; every finding is fixed or listed with a reason; line count and behavior changes are reported; checks pass on the final tree; integration tests that could not run are named.
