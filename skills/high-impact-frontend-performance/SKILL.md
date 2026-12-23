---
name: high-impact-frontend-performance
description: "Profile frontend speed and verify browser releases. Use for slow interactions, waterfalls, large bundles, Core Web Vitals, hydration, resource leaks, SEO, browser security, Playwright and end-to-end regression checks. Not for visual or accessibility defects (use high-impact-frontend-ui)."
---

# High-Impact Frontend Performance and Verification

## First decision
Start with the slow action or failing journey, a baseline and a comparable retest. Separate field data from lab measurements and separate a successful build from a verified browser interaction. See [Browser traces and controlled comparisons](references/decision-guide.md) for edge cases and worked examples.

Read [frontend quality and tooling decisions](references/performance-quality-decisions.md). Inspect actual user journeys, target browsers/devices, network and deployment. Use existing tools and official version docs. Measure real bottleneck before optimizing; do not equate a single synthetic score, test count or lint pass with production quality.

- Identify performance owner: server/edge/API latency, initial asset/JS transfer, render/commit, main-thread work, layout shifts, memory, repeated requests. Use repeatable baseline and same environment/workload after changes; distinguish lab vs real-user evidence. Prioritize actual dominant bottleneck.
- Prefer route-level splitting, fewer dependencies/requests, correct cache, responsive assets and bounded render; avoid indiscriminate memoization, lazy loading above-the-fold critical resources or speculative optimization. Clean up subscriptions, listeners, workers, map/chart resources and obsolete requests.
- Protect browser/edge/server boundaries: no secrets in client output or telemetry; backend authoritative for access; escape/sanitize intentionally rendered HTML; use auth-appropriate CSRF/session protections, scope cache, verify CORS/CSP and credential transport for real target. Do not assume client guards, robots or obscure URLs are security.
- Test actual user flows using semantic selectors and deterministic data, success and negative paths, keyboard, responsive/zoom, auth/tenant switching, errors/timeouts/offline where relevant, route back/refresh, mutation and persisted effects. Use browser tests for real integration; component tests and mocks support but don't replace E2E.
- Run final configured lint/format/strict TS/build/unit/component/integration/E2E on exact final source when available. Verify rendered view and interactions in target viewports; report tool scope, actual numbers, skips and limitations. Do not suppress checks, invent measurements or claim production-ready. Release only when authorized.
