# FPI 0000 — Frontend Problem Index

A searchable problem-to-pattern dictionary. FPI IDs are local selectors, not severity or frequency claims. Read the symptom, verify the actual cause and apply the minimal valid fix. Cross-stack security and storage issues also consult the Backend Problem Index in high-impact-coding. Verify actual version-sensitive APIs in official docs.

| ID | Signal | Preferred remedy and proof |
|---|---|---|
| FPI-001 | Unclear stack selection | Requirements and deployment matrix; keep existing compatible stack |
| FPI-002 | SEO content missing in HTML | SSG/SSR/hybrid if requirements justify; inspect rendered response and metadata |
| FPI-003 | Auth dashboard needs interactions | Modular CSR or framework client islands; avoid SSR if no benefit |
| FPI-004 | Interactive widget in mostly static pages | Islands/progressive enhancement; confirm JS footprint and accessibility |
| FPI-005 | Hydration mismatch | Deterministic server/client render, browser-only state after appropriate boundary; no global suppress |
| FPI-006 | Server secrets bundled | Correct client/server module boundary; inspect built output |
| FPI-007 | Duplicated feature modules | Cohesive feature slices and stable shared primitives; trace imports |
| FPI-008 | Circular imports/layers | Directed dependencies, explicit public API; remove cycle |
| FPI-009 | Many teams blocked on shared releases | Compare modular monolith, monorepo packages, independent routes, MFE; quantify release friction |
| FPI-010 | MFE runtime conflicts | Shell/contracts, singleton policy, version compatibility, isolation/rollback tests |
| FPI-011 | Unnecessary library proliferation | Inventory overlapping capabilities; choose native/framework or one supported library |
| FPI-012 | UI/BE contract drift | Generated typed client/versioned schema; verify real API |
| FPI-013 | Prop drilling | Composition, scoped context or feature state based on ownership |
| FPI-014 | Global store for local values | Local state or form owner; verify reset/lifecycle |
| FPI-015 | Server data copied into store | Query/cache owner; derive UI state; validate invalidation |
| FPI-016 | Duplicate fetches | Cache/dedup keyed by identity/filter; check requests |
| FPI-017 | Stale cross-tenant cache | Identity-aware keys, cancel/reset on switch/logout; isolate and test |
| FPI-018 | Derived state stored and synchronized | Compute from source, selectors/pure functions; avoid effect loops |
| FPI-019 | Stale closure/incorrect effect | Correct dependency/lifecycle, pure render; test rerender/change |
| FPI-020 | Request race | Cancel obsolete work, sequence/latest intent, cleanup; test slow/failing response |
| FPI-021 | Mutations duplicate | Disable only while needed, idempotency server-side, invalidation and retry policy |
| FPI-022 | Optimistic update corrupts cache | Rollback/reconcile, scoped optimistic patch; test conflicting update |
| FPI-023 | Loading flashing or layout shifts | Predictable dimensions, meaningful load/empty/error states |
| FPI-024 | Filters lost on refresh/back | URL search params for shareable navigation state |
| FPI-025 | Form duplicated validation | Schema at boundary, native/simple form or one form library; server validation authoritative |
| FPI-026 | Multi-step illegal workflow states | Reducer/discriminated state machine; tests for transitions |
| FPI-027 | Session persistence confusion | Auth provider/server session, safe cookie/storage policy and expiry/refresh handling |
| FPI-028 | Polling excess/realtime drift | Polling/SSE/WebSocket based on requirements; reconnect/resync/backoff |
| FPI-029 | Offline edit lost | Explicit offline requirements, durable queue, conflict/idempotency policy |
| FPI-030 | Giant component | Extract meaningful cohesive feature/primitive, not trivial wrappers |
| FPI-031 | Copy-pasted widgets | Composition and typed variants; consolidate real shared semantics |
| FPI-032 | Inconsistent visual spacing/colors | Design tokens/theme, reuse UI primitives; inspect responsive rendering |
| FPI-033 | CSS collisions | Scoped CSS/modules or project convention; predictable cascade |
| FPI-034 | Complex conditional styling | class map/variants, CSS state selectors; no heavy dependency for trivial logic |
| FPI-035 | Click-only custom controls | Native semantics, keyboard and focus; test dialog/menu/select |
| FPI-036 | Missing accessible names | Labels, text alternatives, status semantics; accessibility audit + manual keyboard |
| FPI-037 | Responsive overflow | Intrinsic layout, min/max, grid/flex, wrap; actual small/large viewports |
| FPI-038 | Dense dashboard unreadable | Hierarchy, typography, spacing, contextual controls; show useful data not filler |
| FPI-039 | Huge table/list | Server pagination or virtualize only if measured; keyboard/scroll/selection stability |
| FPI-040 | UI requests hidden action failure | Visible actionable error/retry, no false success; real workflow test |
| FPI-041 | Slow interaction | Profile main thread, renders, JS long tasks; reduce unnecessary work |
| FPI-042 | Large initial bundle | Analyze chunks/dependencies, route split, eliminate unused code; measure |
| FPI-043 | Slow largest paint | Prioritize real hero/content, image sizes, request path and server timing |
| FPI-044 | Layout instability | Stable dimensions, fonts and reserved placeholders; verify |
| FPI-045 | Excessive memoization | Profile first, stable props/selectors where useful; avoid blanket memo |
| FPI-046 | Heavy computation UI freeze | Algorithm optimization, defer/worker only with measured need |
| FPI-047 | XSS/unsafe HTML | Framework escaping, vetted sanitation for required HTML, CSP defense-in-depth |
| FPI-048 | CSRF/session mistake | Match auth transport, server protections, scoped credentials; real negative test |
| FPI-049 | UI RBAC mistaken for auth | Backend object authorization; UI visibility reflects but never enforces security |
| FPI-050 | Secrets/logs in browser | Public env explicit allowlist, redaction, inspect builds/telemetry |
| FPI-051 | Bad route recovery | Error boundaries/route not-found and retry, preserve user intent |
| FPI-052 | E2E flaky | Deterministic data, semantic selectors, wait for observable state, avoid arbitrary sleeps |
| FPI-053 | Snapshot-only testing | Verify actual user interaction, network contracts and state changes |
| FPI-054 | Static mock reported complete | Wire real endpoint, validate actual persistence and UI state |
| FPI-055 | SEO index wrong | robots/canonical/sitemap/metadata aligned with public intent; auth not robots |
| FPI-056 | Unobservable production failures | Error telemetry, redacted context, version/correlation, RUM where warranted |
| FPI-057 | Unstable release/dependency | Verify supported versions/licenses, lockfile, build and rollback |
| FPI-058 | Broad refactor only formats | Scope ledger; semantic findings, behavior tests, final-state checks |
| FPI-059 | Chart/map uncontrolled memory | Limit samples/tiles/layers, dispose observers/resources, profile |
| FPI-060 | i18n/timezone/money bugs | Locale-aware formatting, explicit zones/currency, stable keys, bidirectional layout where needed |
| FPI-061 | Images/assets inaccessible or heavy | Responsive sizes, appropriate formats, alt, lazy/eager per priority, legal provenance |
| FPI-062 | UI permits accidental destructive action | Explicit affordance, authorized operation, meaningful confirmation when warranted, recovery |
| FPI-063 | Mobile/Safari incompatibility | Target browser matrix, feature detection/progressive fallback; test relevant engines |
| FPI-064 | API and client cache competing | One owner per data lifetime; explicit fetch/cache/invalidate semantics |
