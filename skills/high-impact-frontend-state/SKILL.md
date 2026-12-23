---
name: high-impact-frontend-state
description: "Debug or implement remote data, query caches, form drafts, URL filters, optimistic updates, realtime events or auth transitions. Use for stale screens, races, duplicate mutations, invalidation, offline recovery and state library decisions. Not for styling or layout (use high-impact-frontend-ui)."
---

# High-Impact Frontend State

## First decision
Name the authoritative owner of each value, its lifetime and how older responses are discarded. For a bug first reproduce the order of events, including rejected requests and navigation. See [Replay races and preserve user intent](references/decision-guide.md) for edge cases and worked examples.

Read [library selection for state and data](references/state-library-decisions.md). Inspect current state owners, installed libraries, framework data fetching and API schema. Choose native/framework or existing solution first; do not add duplicate query/cache, global stores, form or schema libraries by default. Verify actual versions/official APIs before selecting.

## State ownership

- Separate ephemeral UI state (component), shared feature UI state (composition/context/store), navigation state (URL/router), remote server state (framework cache/query library), form drafts (form owner), authentication (provider/session), persisted offline data (explicit durability/conflict policy). Derive computed values rather than synchronized copies. Avoid global state for local inputs and effects on pure derived values.
- Trace a real mutation: validation → authorized API call → pending feedback → success/reconcile/invalidate or failure/retry/rollback. Ensure cache keys include scope, identity/tenant, filters and pagination where relevant; cancel or reset on logout/tenant switch. Never expose another tenant's cache. No client-only trust or credential leakage.
- Use typed generated clients when available and boundary runtime validation where needed; preserve omitted/null/falsy, IDs, timezone/unit semantics, errors and legacy protocol. Don't spread arbitrary form payload into privileged API fields. Server remains authoritative.
- Keep rendering pure, use effects for external synchronization, clean up subscriptions/observers/requests. Avoid stale closures, infinite effects, unnecessary request loops and eager fetch triggering. Choose framework loaders/cache/queries deliberately; preserve SSR/client hydration determinism.
- Handle empty/loading/partial/error/stale/offline, permission, session expiry, race, pagination, retry and optimistic conflicts. Avoid pessimistic global blocking when only a row/action is pending.
- Test actual API integration, scoped cache, query invalidation, optimistic rollback, refresh/back navigation, cancellation, slow/malformed/error responses, auth/tenant switch, concurrent user actions and state transitions. Report final evidence.
