# State, data and integration library choices

Candidates below are not instructions to install. Existing compatible framework primitives win when sufficient. Check official version docs, framework/SSR compatibility, peer ranges, license, bundle cost, maintenance and accessibility before choosing new dependencies.

| Need | Prefer | When to use optional tool / when not to |
|---|---|---|
| Local interaction | useState/useReducer, Vue refs/reactive, Angular signals, Svelte local reactivity, Solid signals | No global store for isolated local state |
| Pure computed data | derived value/computed/selector | Memoize only measured costly work or stable identity need |
| Shared subtree context | props/composition/context/provider/injection | Scope; don't use broad frequently changing context unnecessarily |
| Shared client state | Existing Redux Toolkit, Zustand, Pinia, NgRx or framework store | Real cross-feature writable state or debug/invariant need; don't store remote cache twice |
| Redux Toolkit | Complex cross-feature transitions, mature Redux codebase, predictable reducers/devtools | Small local state doesn't require Redux; RTK Query is an alternative data cache if existing |
| Zustand | Lightweight React client store for shared client UI | Not default server-state cache; SSR/request isolation matters |
| Pinia/NgRx/framework equivalent | Existing ecosystem and actual app state needs | Don't mix several stores arbitrarily |
| React query data | TanStack Query or existing SWR/RTK Query | Remote caching, invalidation, mutation/refetch/pagination benefits; simple framework loader or screen fetch may suffice |
| Vue/Svelte/Angular data | Existing framework loaders, native HTTP client/observables or compatible query adapter | Verify strategy and integration before adding |
| Next/other fullstack data | Framework server loaders/fetch/cache when suitable | Browser query library only for actual client-side refetch/mutations or interactive caching; avoid duplicate owner |
| REST transport | native fetch/framework HTTP client or generated OpenAPI client | Axios when existing interceptors/transport behavior justified; don't add for basic fetch |
| GraphQL | Existing generated client, Apollo or urql if normalization/cache/subscriptions needed | No GraphQL client for REST; native transport for genuinely simple requests |
| Forms | Native HTML, framework forms, controlled/uncontrolled inputs | React Hook Form, Angular reactive forms, VeeValidate, Svelte equivalent for large/complex forms and integration; don't add for tiny simple form |
| Schema | Existing parser/schema; TypeScript for static contracts | Zod, Valibot, Yup or framework validator for runtime inputs; one library and server validation always |
| URL filters | Native router search params | Use URL for sharable filters, tabs if navigational; not secrets or transient input |
| Complex workflow | reducer, discriminated union, transition table | XState or equivalent only for actual complex statechart, parallel/nested transitions, external effects |
| Streams | native event handlers, async iterators/observables per framework | RxJS when existing Angular/reactive stream complexity merits it; not a default in React |
| Realtime | bounded polling for low frequency, SSE for server-to-client, WebSocket for two-way | Socket.IO only when protocol/server compatibility/reconnect/room needs justify; handle reconnect and resync |
| Offline | online-first by default | IndexedDB + dedicated helper (e.g. Dexie) or service worker/Workbox when true offline durability, expiry, conflict and sync contracts exist |
| Browser auth | project auth provider and server session | Auth.js/provider SDK or equivalent when aligned with backend, auth model and target version; no homegrown security claims |
| Date/currency | Intl, platform APIs | date-fns/Luxon or supported equivalent when complex timezone/calendar operations justify; keep authoritative UTC/units |
| Collection utils | native map/filter/reduce/set/map | Lodash-like utility only when concrete missing functionality/legacy needs prove value; avoid all-in import |

## React/Next-specific principles

Keep server-only data/secrets in server boundary. Use client components only for interactivity/browser APIs where framework requires. Verify actual version's server action, caching, suspense and route conventions. Avoid useEffect-driven derived state; choose owning query/loader. For client effects, track dependencies and cleanup; test request races. Do not add global context/providers per feature without a real shared owner. Avoid hook rules violations, unstable keys, data fetching on each render or blanket memoization.

For all frameworks: preserve semantics on empty, failure, abort, null, stale and session expiration; measure network calls and render counts, use user-visible errors and deterministic tests.
