---
name: high-impact-frontend-state
description: Own client state and data flow — stale data, cache invalidation, races, optimistic updates, query keys, form drafts, URL filters, realtime/offline synchronisation, auth/tenant transitions. Use when the screen shows old, wrong, duplicated, or late data, or when deciding where a value should live. Not for component/layout/accessibility implementation (high-impact-frontend-ui), building a whole page/feature end to end (high-impact-frontend), SSR vs CSR or module-boundary choices (high-impact-frontend-architecture), measured bundle/render speed (high-impact-frontend-performance), or server-side correctness of the API itself (high-impact-backend).
---

# High-Impact Frontend State

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · [anti-rework](../../shared/anti-rework.md) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md). Neighbours: [frontend](../high-impact-frontend/SKILL.md) · [frontend-ui](../high-impact-frontend-ui/SKILL.md) · [frontend-architecture](../high-impact-frontend-architecture/SKILL.md) · [frontend-performance](../high-impact-frontend-performance/SKILL.md).

## First decision

Name the authoritative owner of each value, its lifetime, and how older responses are discarded. "The UI shows old data" is an ownership problem: two copies of one fact, or a late response winning. A refetch timer or a timeout only hides it. For a bug, reproduce the order of events first — requests, responses, navigation, rejected calls — before changing code. Shortest path: delete the extra copy and derive the value; use the query library, URL, or form state already present before adding a store.

## Working rules

### One owner per value

- Classify before storing: ephemeral UI state (component), shared feature UI state (composition/context/store), navigation state (URL/router), remote server state (framework cache/query library), form drafts (form owner), authentication (provider/session), persisted offline data (explicit durability and conflict policy).
- Derive computed values; never synchronise copies with effects. An effect copying props into state is a bug with a delay fuse. Keep rendering pure; effects are for external synchronisation, with cleanup of subscriptions, observers, and requests.
- Global state is for genuinely shared, long-lived values. Local inputs in a global store make every keystroke everyone's business and every bug non-local.
- Choose native/framework or the existing solution first. Do not add a second query/cache, store, form, or schema library beside the one already installed; verify actual versions and official APIs before selecting anything new.

### Remote data, cache, and mutations

- Cache keys include scope, identity/tenant, filters, and pagination where relevant. Cancel or reset on logout and tenant switch; never expose another tenant's cached data, even briefly.
- Trace every mutation end to end: validation → authorised API call → pending feedback scoped to the row/action (not a global blocker) → success with reconcile/invalidate, or failure with retry/rollback. Optimistic updates need a written rollback and conflict story before they ship.
- Discard stale responses deliberately: cancellation, request sequencing, or query-library semantics — pick the mechanism the stack provides and use it consistently. Avoid stale closures, infinite effects, request loops, and eager fetching that fires before intent.
- Use typed generated clients where available and runtime validation at the boundary where the payload is untrusted. Preserve omitted vs null vs falsy, IDs, timezone/unit semantics, and error shapes; never spread an arbitrary form payload into privileged API fields. The server remains authoritative; no client-only trust, no credential leakage into state or logs.
- Preserve SSR/client hydration determinism: server and first client render must agree, or the mismatch becomes flicker, lost input, and hydration errors.

### Forms, URL, realtime, offline

- Form drafts have one owner, survive the interruptions the product promises (navigation, refresh, session expiry where stated), and are cleared on success or explicit discard — not by accident.
- Shareable, bookmarkable, back-button-meaningful state belongs in the URL; transient hover/menu state does not.
- Realtime events reconcile against server truth (version, timestamp, or refetch of the affected scope); an event stream is not a database. Offline queues state their conflict policy: last-write-wins, server-wins, or user-resolved — chosen, not discovered.

### Failure modes

- **Two copies, one fact:** list in cache and again in a store, updated in one place. Fix: one owner, derive the rest.
- **Late response wins:** slow earlier request overwrites newer data after a filter change. Fix: cancellation/sequencing, reproduced in a test.
- **Cache key too coarse:** tenant or filter missing from the key, wrong data served confidently. Fix: key audit against scope/identity/filters.
- **Optimistic without rollback:** UI says saved, server said no. Fix: rollback + visible error, or do not go optimistic.
- **Effect loop:** effect sets state it depends on. Fix: derive during render or move the trigger to the event.

### Worked example

Input: "After editing a customer, the list still shows the old name until refresh." Decision: reproduce the sequence — mutation succeeds, list query not invalidated (or key mismatch), detail cache updated only. Bad: add a refetch interval or `window.location.reload()`. Good: invalidate/update the list scope with the same key shape the list uses, keep the row pending until reconcile, add a test that edits and asserts the list without refresh. Output shape: owner map for the value, event sequence found, fix at the ownership point, race/rollback checks run.

## Gates

- Approval before: adding a state/data library, changing cache scope or persistence, or altering auth/session handling.
- No optimistic update, offline queue, or cross-tab sync without a stated conflict and rollback policy.
- Any change touching tenant/user switching is security-relevant: prove no cross-tenant cache exposure before calling it done.

## Verification

- Junior: one owner per value; loading, error, and empty states work; no effect copies props into state.
- Senior: races, retries, optimistic rollback, tenant/user switch, stale tabs, lost drafts, session expiry, slow/malformed/error responses, back/refresh navigation, concurrent actions.
- Staff: should the server own this instead; can the wrong state be made unrepresentable; does every feature follow the same rule?
- Test against the real API (or a faithful contract double, labelled as such), in a real browser where navigation/cache behaviour matters; report the evidence, not the intention.

## Bring in support

| Support skill | Call it when |
|---|---|
| [high-impact-frontend](../high-impact-frontend/SKILL.md) | The fix expands into whole-feature wiring and acceptance |
| [high-impact-frontend-ui](../high-impact-frontend-ui/SKILL.md) | Pending, error, or conflict states need component design |
| [high-impact-frontend-architecture](../high-impact-frontend-architecture/SKILL.md) | Rendering mode or boundaries cause the data problem |
| [high-impact-frontend-performance](../high-impact-frontend-performance/SKILL.md) | Correct data, but fetching/rendering it is measurably slow |
| [high-impact-backend](../high-impact-backend/SKILL.md) | Server returns wrong/late data or needs idempotency |
| [high-impact-quality](../high-impact-quality/SKILL.md) | A race needs a repeatable regression test in CI |

## Output format

Lead with the ownership verdict: value, owner, lifetime, stale-response rule. Then: event sequence reproduced, change made, cache-key/invalidation scope, race/rollback/tenant checks run, remaining risk, next step.

## Source map (verify live, cite in output)

Hierarchy and citation rules: [source-of-truth](../../shared/source-of-truth.md). Verify live before citing cache defaults or API behaviour — they change by version; cite the doc beside the ownership/invalidation decision.

- Official/framework docs: TanStack Query docs — FOR server-state cache semantics: query keys as cache identity, staleTime (freshness) vs gcTime (retention), invalidation scope. React docs (react.dev) — FOR local state, derived-vs-stored state, effects, and preserving/resetting state by key. Redux Toolkit / RTK Query docs — FOR shared client state and tag-based invalidation when Redux is already the store. XState/Stately docs — FOR explicit state machines/statecharts when boolean flags have multiplied into impossible combinations. MDN Web Docs — FOR platform storage/history/URL state behaviour and limits.
- Books: Martin Kleppmann, *Designing Data-Intensive Applications* (2017) — FOR consistency/replication reasoning: the client copy is a cache of server truth, so name its staleness and conflict rule. Martin Fowler, *Refactoring: Improving the Design of Existing Code*, 2nd ed. (2018) — FOR safely moving state ownership without changing behaviour, under tests.
- Academic: David Harel, "Statecharts: A Visual Formalism for Complex Systems", *Science of Computer Programming* 8(3), 1987 — FOR hierarchy/concurrency modelling when flat flag-soup explodes; the formalism behind statechart libraries.

## Top 1% vs average

Average adds a global store and copies server data into it, then patches stale screens with refetch-everywhere and spinner flags. Top 1% classifies first — server cache vs client UI vs URL vs form draft — gives each value one owner and lifetime, puts every fetch input in the cache key, defines the stale-response and rollback rule, and reproduces the race as an event sequence before fixing it. The tell: average can say where data is stored; top 1% can say who owns it, when it is stale, and what wins when two responses arrive out of order.
