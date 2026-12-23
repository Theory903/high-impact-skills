# Frontend performance, security and verification tooling

Candidates require real compatibility/maintenance/lifecycle review. Avoid overlapping tools by default. For current standards and security decisions verify official authoritative docs; do not freeze version-specific behavior or numeric thresholds in this guide.

| Problem | Appropriate starting point | Evidence / when extra tool helps |
|---|---|---|
| Loading and interaction | Browser DevTools Network/Performance; real traces | Measure target device, network, route; Web Vitals library or existing RUM when real-field observability needed |
| React re-renders | React DevTools Profiler; identify costly component/props/state | Memo, selectors, split state only when observed benefit or correctness need |
| Vue/Angular/Svelte renders | Framework tooling and browser performance | Use native reactive patterns, avoid redundant updates before extra packages |
| Bundle size | Framework/build analyzer and dynamic import/route splitting | Compare actual compressed transfer/chunk cost; reject duplicate libraries and large incidental imports |
| Long task | Better algorithm, more efficient data shaping, reduce render work | Worker/Comlink only if heavy compute and transfer cost justify; cleanup/abort |
| LCP/late content | Trace API/TTFB, critical resource request/render, correct responsive media | Server render/hybrid only if actual requirements; preload critical assets sparingly |
| CLS | Reserve image/placeholder dimensions, stable fonts/layout | Inspect visual shift sources; no late banners without reserved room |
| INP/interactivity | Reduce synchronous JS/layout and handler work | Profile interactions, not average FPS alone |
| Large data list | Server paging, filters, virtualize if proven | Bounded DOM/memory, keyboard focus and scroll restoration |
| Repeated API calls | One scoped data/cache owner, dedupe/cancel | Inspect query and identity keys, actual network volume |
| Cache isolation | Private/user-specific caching; server checks, key scope, reset during auth switch | Negative cross-tenant/session tests; inspect headers and edge cache behavior |
| Browser security | Framework escaping and native safe APIs, CSP defense-in-depth | DOMPurify or equivalent for truly necessary untrusted HTML, verified config; never use sanitizer as authorization |
| Auth and session | Existing backend/provider verified server sessions or token model | Test CSRF according to auth mechanism, expiry/refresh/cookie attributes, logout, privilege boundaries |
| Type and format | Existing tsc/framework type checker, ESLint/Biome, Prettier or configured formatter | Strict project configs; no redundant linters, blanket ignores or type weakening |
| Unit/component tests | Existing Vitest/Jest/framework test runner, Testing Library or ecosystem equivalent | Test observable behavior and pure domain rules rather than implementation snapshots |
| Browser integration | Playwright or existing Cypress/WebDriver equivalent | Real navigation, browser engines, network/error, auth and persistence; don't duplicate E2E suites |
| API fixtures | Real integration environment preferred | MSW for deterministic unit/component network scenarios; label mocked vs real evidence |
| Accessibility | Native semantics + manual keyboard, screen-reader checks appropriate to risk | axe-core/Playwright integration or existing audit to catch automated subset; manual checks still required |
| Visual tests | Reference screenshots/render inspection, responsive actual viewports | Existing screenshot regression service when design complexity warrants; avoid brittle snapshots for harmless changes |
| Error telemetry | Existing safe logging and error tracking | Sentry or OpenTelemetry-compatible tracing if operational requirements justify; redact PII/secrets |
| SEO | Public render/metadata/sitemap/canonical/rel attributes, structured data when pertinent | Inspect rendered HTML, crawl rules, indexing intent; keep private data auth protected, not robots-only |
| Build/deploy | Current lockfile, supported toolchain, build artifacts and environment validation | Preview/staging, CI gates, rollback and controlled dependency upgrades; test target hosting constraints |

## Final acceptance matrix

Cover critical journeys and permissions, empty/loading/error and retry behavior, API contracts and persisted changes, responsive width/zoom, keyboard focus/control names/reduced motion, actual browser support, locale/timezone/date and money, no console/network critical errors, no inaccessible dead control, no unexpected cache leakage, measured performance where required, reproducible build and final test results. Explicitly separate static review, synthetic measurement, mocked test, real integration and production evidence. No check ran unless recorded, no prior revision used as final verification.
