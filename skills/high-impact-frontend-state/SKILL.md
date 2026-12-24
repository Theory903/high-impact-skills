---
name: high-impact-frontend-state
description: "Debug or implement remote data, query caches, form drafts, URL filters, optimistic updates, realtime events or auth transitions. Use for stale screens, races, duplicate mutations, invalidation, offline recovery and state library decisions. Not for styling or layout (use high-impact-frontend-ui)."
---

# High-Impact Frontend State

## First decision
Name the authoritative owner of each value, its lifetime and how older responses are discarded. For a bug first reproduce the order of events, including rejected requests and navigation. See [Replay races and preserve user intent](references/decision-guide.md) for edge cases and worked examples.

## Think it through
Do this quietly before acting. Scale it to the task: seconds for a one-line fix, real effort for a costly or hard-to-reverse choice. Show the conclusion and its reason, not the steps.

1. **Real problem.** Work out what the person needs to be true when you finish, and why now. If the request is a proposed fix, check it against the cause.
2. **Evidence.** Look at the real sequence of events, requests and cache entries before forming a view. Know which parts you saw and which you assume.
3. **Paths.** Consider different kinds of answer, including doing nothing, removing something or reusing what exists. For an obvious small task, skip this.
4. **Shortest complete path.** Take the one with the fewest moving parts that fully solves the problem, including its failure cases. Short never means dropping a check that protects people, money or data.
5. **Prove it.** Try to break your own answer, then check it against step 1. If the evidence disagrees, change the answer.

**What the request may hide:** "The UI shows old data" is an ownership problem: two copies of one fact, or a late response winning. A refetch or timeout only hides it.

**Shortest path here:** Delete the extra copy and derive it. Use the query library, URL or form state already present before adding a store.

Pass all three levels before you finish. Raise only what changes the result; do not widen the scope on your own.

- **Junior, is it right?** One owner per value; loading, error and empty states work; no effect copies props into state.
- **Senior, will it hold?** Races, retries, optimistic rollback, tenant or user switch, stale tabs and lost drafts.
- **Staff, is it the right thing?** Should the server own this instead? Can the wrong state be made unrepresentable, and does every feature follow the same rule?

## Bring in support
This skill leads and owns the result. Call a supporting skill only when its condition is true; most small tasks need none.

| Support | Call it when |
|---|---|
| `high-impact-backend` | The server returns wrong or late data, or needs idempotency |
| `high-impact-frontend-ui` | Pending, error or conflict states need designing |
| `high-impact-control-flow` | The state machine is tangled |
| `high-impact-quality` | A race needs a repeatable test |

Load it by name with your skill tool, or read `../<skill-name>/SKILL.md`. Give it one specific question and what you already know, use its answer, then return here. If the main problem turns out to belong to it, say so and let it lead. A supporting skill does not call the lead back or start its own chain. If another installed skill fits a specific tool or file type better, use that; if a skill is missing, continue with the rules here.

## Working rules
Read [library selection for state and data](references/state-library-decisions.md). Inspect current state owners, installed libraries, framework data fetching and API schema. Choose native/framework or existing solution first; do not add duplicate query/cache, global stores, form or schema libraries by default. Verify actual versions/official APIs before selecting.

## State ownership

- Separate ephemeral UI state (component), shared feature UI state (composition/context/store), navigation state (URL/router), remote server state (framework cache/query library), form drafts (form owner), authentication (provider/session), persisted offline data (explicit durability/conflict policy). Derive computed values rather than synchronized copies. Avoid global state for local inputs and effects on pure derived values.
- Trace a real mutation: validation → authorized API call → pending feedback → success/reconcile/invalidate or failure/retry/rollback. Ensure cache keys include scope, identity/tenant, filters and pagination where relevant; cancel or reset on logout/tenant switch. Never expose another tenant's cache. No client-only trust or credential leakage.
- Use typed generated clients when available and boundary runtime validation where needed; preserve omitted/null/falsy, IDs, timezone/unit semantics, errors and legacy protocol. Don't spread arbitrary form payload into privileged API fields. Server remains authoritative.
- Keep rendering pure, use effects for external synchronization, clean up subscriptions/observers/requests. Avoid stale closures, infinite effects, unnecessary request loops and eager fetch triggering. Choose framework loaders/cache/queries deliberately; preserve SSR/client hydration determinism.
- Handle empty/loading/partial/error/stale/offline, permission, session expiry, race, pagination, retry and optimistic conflicts. Avoid pessimistic global blocking when only a row/action is pending.
- Test actual API integration, scoped cache, query invalidation, optimistic rollback, refresh/back navigation, cancellation, slow/malformed/error responses, auth/tenant switch, concurrent user actions and state transitions. Report final evidence.
