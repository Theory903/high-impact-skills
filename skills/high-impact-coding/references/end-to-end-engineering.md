# Root-cause engineering and complete changes

Use for bug fixes, refactors, multi-layer features, legacy cleanup, and incomplete or falsely working paths. Scale the process to the risk; a simple defect does not need a design document.

## Diagnostic method

1. Establish actual vs expected behavior and a minimal reproduction with relevant inputs, request context, runtime errors, and state. Inspect versions/configuration and real integration contracts rather than guessing.
2. Trace data and control flow backward from the symptom to its first incorrect assumption, value, state transition, or side effect. Identify the owner of that invariant and which other callers share it. Separate symptom, trigger, cause, and contributing factors.
3. Validate the hypothesis with a failing test, trace, targeted inspection, or safe experiment. Avoid speculative fixes and repeatedly rerunning the same failing command.
4. Choose the simplest permanent correction that preserves the required interface. Include related surfaces that must change for the correction to work, not every superficially similar path.
5. Prove regression behavior by exercising the original failure and neighboring valid cases. Preserve existing user modifications; do not delete unrecognized or unrelated files.

## Symptom patches vs owning-boundary fixes

| Observed problem | Patchwork to avoid | Coherent repair to investigate |
|---|---|---|
| Wrong totals shown in UI | Hardcoded adjustment in component | Verify authoritative amount/currency/aggregation rule; repair shared calculation and affected consumers |
| Duplicate records under concurrency | Pre-insert existence check alone or process-local lock | Unique business key scoped correctly, atomic write, explicit conflict/idempotency semantics |
| Cross-tenant data shown | Hide rows in browser | Enforce tenant/authorization policy throughout server reads/writes, jobs, caches and relevant database constraints |
| API returns a value of the wrong type | Blanket cast, ignore directive, or client fallback | Repair schema/serializer or producer contract, migrate consumers if needed, add contract tests |
| Worker drops or duplicates events | Catch-all retry or manually mark jobs successful | Verify acknowledgment, transaction boundaries, durable state, idempotency, retry classification and recovery |
| Stale cache | Clear entire cache on each request | Correct cache key and ownership/invalidation semantics or remove cache if unnecessary |
| Endpoint times out | Increase timeout indefinitely | Investigate query plans, payload sizes, expensive calls and concurrency; address measured bottleneck |
| Missing feature integration | Add demo fixture or dummy endpoint | Wire real business behavior to caller, real persistence, authorization, responses, status and errors |
| Invalid data sporadically accepted | Add scattered validation in callers | Centralize invariant at domain and persistence boundary; validate external input at ingress |

Treat these as hypotheses, not universal prescriptions. Inspect actual constraints first.

## Complete feature implementation

For a real user-facing flow, identify which of these surfaces apply and complete them together:

- Request/UI: real event handlers, form validation, loading/empty/error states, accessible controls, and real API calls.
- API: typed request/response, input validation, authentication, authorization, correct status/error semantics and compatibility.
- Domain: authoritative business rule, invariants, explicit state transitions, atomic effects and correct outcomes.
- Persistence: correct constraints, relationships, indexes based on access patterns, transactions and safe migrations. Consider existing data and concurrent operations.
- Async/external effects: actual connector behavior, payload/schema validation, bounded retry, idempotency, handoff durability and error propagation.
- Verification/operations: appropriate regression tests, real integration or end-to-end checks where possible, meaningful observation and safe release/rollback when applicable.

Never declare the entire flow done because a single layer exists. When another team/component is required, describe the exact contract and dependency; don't invent the missing interface or silently substitute mock behavior.

## Shortest path and safe replacement

Prefer reuse of correct code over reimplementation. Modify the existing owner before adding a wrapper. When replacement is needed, identify direct and indirect callers, old variants, test coverage, stored data, public consumers, feature flags, generated artifacts and deployment compatibility. Delete only verified obsolete code with no required callers; keep required adapter or compatibility paths narrow and name their purpose. For breaking or high-risk changes, use compatible migrations (expand, backfill/validate, switch, contract) as appropriate and follow project release approvals. Do not delete historical migrations to simplify the file count.

Keep the solution at the natural boundary. Fix one invariant once, and propagate contract changes through the real path. Avoid large unrelated refactors and resist switching frameworks or introducing new dependencies just to solve a localized issue. Minimize complexity across code, infrastructure, operational ownership and future maintenance, not just the number of lines added today.

## Example: atomic reservation

If two requests reserve the last unit, a separate read then update can oversell even if each call checks stock first. When the existing PostgreSQL schema and transaction model support it, express the invariant in the write:

```sql
UPDATE inventory
SET available = available - :quantity
WHERE tenant_id = :tenant_id
  AND sku_id = :sku_id
  AND available >= :quantity
RETURNING available;
```

Validate positive quantity and authorization before this call. Interpret an empty result according to the existing domain contract (without leaking inaccessible records). Include any linked reservation record and necessary idempotency key in the same transaction where applicable. Test concurrent attempts with a real database; neither request-local locks nor mocked sequential unit tests prove multi-worker safety. A database check constraint can protect the invariant from other write paths where justified and compatible with existing data.

The point is not to copy this query everywhere: repair the boundary that owns stock and ensure all callers use it.

## Definition of done

Check only relevant gates, and give a precise blocker if one cannot be satisfied:

- The root cause or new requirement is addressed with an evidence-based change.
- Actual entry points reach the real implementation; no production placeholders or disguised failure.
- Invariants, authorization, data integrity, behavior and compatibility are preserved.
- Related callers, contract/schema changes, migrations and docs are aligned; superseded paths removed safely.
- Regression and relevant boundary/failure/concurrency tests pass; available checks were actually executed.
- The diff contains no unrelated or ceremonial changes. State remaining uncertainty, unrun checks, required rollout work or approval honestly.
