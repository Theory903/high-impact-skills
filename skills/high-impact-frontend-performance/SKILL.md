---
name: high-impact-frontend-performance
description: "Profile frontend speed and verify browser releases. Use for slow interactions, waterfalls, large bundles, Core Web Vitals, hydration, resource leaks, SEO, browser security, Playwright and end-to-end regression checks. Not for visual or accessibility defects (use high-impact-frontend-ui)."
---

# High-Impact Frontend Performance and Verification

## First decision
Start with the slow action or failing journey, a baseline and a comparable retest. Separate field data from lab measurements and separate a successful build from a verified browser interaction. See [Browser traces and controlled comparisons](references/decision-guide.md) for edge cases and worked examples.

## Think it through
Do this quietly before acting. Scale it to the task: seconds for a one-line fix, real effort for a costly or hard-to-reverse choice. Show the conclusion and its reason, not the steps.

1. **Real problem.** Work out what the person needs to be true when you finish, and why now. If the request is a proposed fix, check it against the cause.
2. **Evidence.** Look at the real trace, network waterfall and field data before forming a view. Know which parts you saw and which you assume.
3. **Paths.** Consider different kinds of answer, including doing nothing, removing something or reusing what exists. For an obvious small task, skip this.
4. **Shortest complete path.** Take the one with the fewest moving parts that fully solves the problem, including its failure cases. Short never means dropping a check that protects people, money or data.
5. **Prove it.** Try to break your own answer, then check it against step 1. If the evidence disagrees, change the answer.

**What the request may hide:** "It feels slow" is about one moment for one kind of user. Find that moment; the cause may be the API rather than the browser.

**Shortest path here:** Fix the largest cost first, usually by sending or doing less. Remove work before memoising it, and stop when the user target is met.

Pass all three levels before you finish. Raise only what changes the result; do not widen the scope on your own.

- **Junior, is it right?** There is a before and after measured the same way, and nothing visible broke.
- **Senior, will it hold?** Low-end devices, cold cache, slow networks, layout shift, memory growth and effects on other routes.
- **Staff, is it the right thing?** What let this regress, and which budget or check would catch it? Is the target worth more than the next feature?

## Bring in support
This skill leads and owns the result. Call a supporting skill only when its condition is true; most small tasks need none.

| Support | Call it when |
|---|---|
| `high-impact-backend` | The trace shows a slow API or query |
| `high-impact-frontend-state` | Requests repeat or caching is wrong |
| `high-impact-frontend-architecture` | The rendering mode is the cause |
| `high-impact-quality` | A budget or check must run in CI |

Load it by name with your skill tool, or read `../<skill-name>/SKILL.md`. Give it one specific question and what you already know, use its answer, then return here. If the main problem turns out to belong to it, say so and let it lead. A supporting skill does not call the lead back or start its own chain. If another installed skill fits a specific tool or file type better, use that; if a skill is missing, continue with the rules here.

## Working rules
Read [frontend quality and tooling decisions](references/performance-quality-decisions.md). Inspect actual user journeys, target browsers/devices, network and deployment. Use existing tools and official version docs. Measure real bottleneck before optimizing; do not equate a single synthetic score, test count or lint pass with production quality.

- Identify performance owner: server/edge/API latency, initial asset/JS transfer, render/commit, main-thread work, layout shifts, memory, repeated requests. Use repeatable baseline and same environment/workload after changes; distinguish lab vs real-user evidence. Prioritize actual dominant bottleneck.
- Prefer route-level splitting, fewer dependencies/requests, correct cache, responsive assets and bounded render; avoid indiscriminate memoization, lazy loading above-the-fold critical resources or speculative optimization. Clean up subscriptions, listeners, workers, map/chart resources and obsolete requests.
- Protect browser/edge/server boundaries: no secrets in client output or telemetry; backend authoritative for access; escape/sanitize intentionally rendered HTML; use auth-appropriate CSRF/session protections, scope cache, verify CORS/CSP and credential transport for real target. Do not assume client guards, robots or obscure URLs are security.
- Test actual user flows using semantic selectors and deterministic data, success and negative paths, keyboard, responsive/zoom, auth/tenant switching, errors/timeouts/offline where relevant, route back/refresh, mutation and persisted effects. Use browser tests for real integration; component tests and mocks support but don't replace E2E.
- Run final configured lint/format/strict TS/build/unit/component/integration/E2E on exact final source when available. Verify rendered view and interactions in target viewports; report tool scope, actual numbers, skips and limitations. Do not suppress checks, invent measurements or claim production-ready. Release only when authorized.
