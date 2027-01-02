---
name: high-impact-frontend-performance
description: Make a web page measurably faster — a 6s page, Core Web Vitals, bundle size, network waterfalls, hydration cost, long tasks, layout shift, memory leaks, performance budgets. Use when speed is the complaint and a before/after measurement can prove the fix; measure before optimising, always. Not for unmeasured structure choices like SSR vs CSR (high-impact-frontend-architecture), stale-data correctness (high-impact-frontend-state), component/layout/accessibility defects (high-impact-frontend-ui), search demand or content strategy (high-impact-seo, which this supports with speed evidence), or building the feature itself (high-impact-frontend).
---

# High-Impact Frontend Performance

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · [anti-rework](../../shared/anti-rework.md) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md). Neighbours: [frontend-architecture](../high-impact-frontend-architecture/SKILL.md) · [frontend-state](../high-impact-frontend-state/SKILL.md) · [frontend-ui](../high-impact-frontend-ui/SKILL.md) · [frontend](../high-impact-frontend/SKILL.md) · [seo](../high-impact-seo/SKILL.md).

## First decision

Start with the slow action or failing journey, a baseline, and a comparable retest. "It feels slow" is one moment for one kind of user; find that moment — the cause may be the API, not the browser. Separate field data (real users, real devices) from lab measurements, and a successful build from a verified browser interaction. No baseline, no optimisation: an unmeasured fix is a guess with a diff attached. Fix the largest cost first, usually by sending or doing less; remove work before memoising it, and stop when the user-facing target is met.

## Working rules

### Measure, attribute, then cut

- Identify the owner of the cost before touching code: server/edge/API latency, asset and JS transfer, render/commit, main-thread long tasks, layout shift, memory growth, repeated requests. Use a repeatable baseline — same route, device class, network profile, cache state, data volume — and retest identically after the change.
- Prefer field evidence where it exists; use lab traces to attribute cause. A single synthetic score is a clue, not production quality, and never report it as user experience.
- Set the target before optimising. Starting points to adapt to the product, not universal law: LCP under about 2.5s, INP under about 200ms, CLS under about 0.1 on the device/network class real users have; initial JS budget agreed per route. State which percentile and population the target describes.
- Rank fixes by measured share of the problem. The waterfall, bundle analysis, and trace decide the order — not the most interesting refactor.

### The usual levers, in order

- Send less: route-level code splitting, fewer/smaller dependencies, tree-shaking verified in the bundle (not assumed), responsive images in modern formats with explicit dimensions, font subsetting and display strategy, compression and correct cache headers.
- Request less and earlier: kill waterfalls by parallelising or moving data needs up, preload only genuinely critical resources, never lazy-load above-the-fold critical content, deduplicate repeated requests at the state layer.
- Do less on the main thread: bound list rendering (pagination/virtualisation where counts justify it), defer non-critical hydration and third-party scripts, break up long tasks, clean up subscriptions, listeners, workers, chart/map resources, and obsolete requests so memory and CPU do not grow per navigation.
- Shift nothing: reserve space for images, embeds, banners, and late content; skeletons match final geometry or they become the shift.
- Avoid indiscriminate memoisation, speculative prefetching of everything, and micro-optimisations below measurement noise. Each added cache is a correctness obligation handed to frontend-state.

### Guard the boundaries while speeding up

- No secrets in client output or telemetry; backend stays authoritative for access; escape/sanitise intentionally rendered HTML; auth-appropriate CSRF/session protections, scoped cache, and CORS/CSP verified for the real target. Client guards, robots files, and obscure URLs are not security, and a faster page that leaks is a worse page.
- Performance work must not regress accessibility: focus order, reduced motion, and readable content during loading are part of the same journey.

### Failure modes

- **Optimising the wrong layer:** memoising components while the API takes 4s. Fix: attribute first; the trace names the owner.
- **Lab-only victory:** score improves on a fast laptop, field data unmoved. Fix: test on low-end device class, cold cache, throttled network; report both.
- **Bundle whack-a-mole:** splitting code while a single dependency or image dominates transfer. Fix: bundle/asset analysis ranked by bytes.
- **Regression by release:** no budget, so every feature adds weight silently. Fix: budget check in CI with an agreed failure mode.
- **Leak as slowness:** each navigation leaves listeners/subscriptions; page degrades over a session. Fix: repeat-navigation memory check.

### Worked example

Input: "The product page takes 6 seconds." Decision: baseline on a mid-range Android profile, cold cache — LCP 6.1s, of which hero image 2.8s (uncompressed, no dimensions), JS parse/execute 1.6s, API waterfall 1.2s. Bad: add memoisation and a loading spinner. Good: responsive compressed hero with reserved space, split reviews/chart code off the critical route, parallelise the two API calls; retest identically — LCP 2.3s, CLS near zero, other routes spot-checked. Output shape: baseline table, cost attribution, changes ranked by measured share, identical-retest results, budget added so it stays fixed.

## Gates

- Approval before: removing features/content for speed, changing cache policy with correctness impact, adding third-party performance tooling, or shipping a budget that will block releases.
- No optimisation without a baseline and a named target; no "faster" claim without an identical retest.
- Stop when the target is met; further optimisation needs a new user-facing justification, not momentum.

## Verification

- Junior: before and after measured the same way, and nothing visible broke.
- Senior: low-end devices, cold cache, slow networks, layout shift, memory growth over repeated navigation, effects on other routes, real-device or closest-available browser checks stated explicitly.
- Staff: what let this regress, which budget or check catches it next time, is the target worth more than the next feature?
- Run final lint/format/type/build and relevant browser/end-to-end checks on the exact final source; report tool scope, actual numbers, skips, and limitations. Never invent measurements or claim production-ready from a lab score.

## Bring in support

| Support skill | Call it when |
|---|---|
| [high-impact-frontend-architecture](../high-impact-frontend-architecture/SKILL.md) | Rendering mode or boundaries are the measured cause |
| [high-impact-frontend-state](../high-impact-frontend-state/SKILL.md) | Requests repeat or caching is wrong |
| [high-impact-frontend-ui](../high-impact-frontend-ui/SKILL.md) | The fast version needs component/layout repair |
| [high-impact-seo](../high-impact-seo/SKILL.md) | Speed evidence feeds a search-visibility decision |
| [high-impact-backend](../high-impact-backend/SKILL.md) | The trace shows a slow API or query |
| [high-impact-quality](../high-impact-quality/SKILL.md) | A budget or check must run in CI |

## Output format

Lead with baseline vs result on the named journey, device, and network. Then: cost attribution, changes ranked by measured share, identical-retest method, field vs lab evidence distinguished, budget/guard added, remaining risk.

## Source map (verify live, cite in output)

Hierarchy and citation rules: [source-of-truth](../../shared/source-of-truth.md). Thresholds and tool audits change: verify live, and cite metric definitions beside the baseline/result they judge.

- Official/standards: web.dev Core Web Vitals (Google) — FOR field metric definitions and good thresholds (LCP, INP, CLS at p75; re-check live, do not quote from memory). Chrome for Developers docs (DevTools Performance panel, Lighthouse) — FOR lab diagnosis: traces, long tasks, layout-shift culprits, and what a Lighthouse score does and does not prove. MDN Web Docs — FOR platform levers and their semantics (resource hints, image loading, caching, workers) before framework tricks.
- Books: Ilya Grigorik, *High Performance Browser Networking* (2013) — FOR latency/protocol reasoning: why round trips and connection setup dominate on real networks. Jeremy L. Wagner, *Web Performance in Action* (2017) — FOR hands-on asset/rendering optimisation workflow. Steve Souders, *High Performance Web Sites* (2007) — FOR the original rule set and its era limits; use for principles, verify each rule against current HTTP/browser behaviour before applying.
- Academic/venue: no single paper sets the budget; field data (CrUX/RUM) and reproducible lab traces are the evidence standard here — report percentile, device, and network with every number instead of citing studies out of context.

## Top 1% vs average

Average runs Lighthouse once on a fast laptop, chases the score, and ships unmeasured "optimisations" (lazy-loading the hero, memoising everything). Top 1% baselines the named journey on a realistic device/network, attributes cost by measured share (server, render-blocking, JS execution, images, third parties), fixes the largest share first, retests identically, separates field from lab evidence, and leaves a budget/guard in CI. The tell: average reports a score; top 1% reports baseline vs result at p75 with the method someone else can rerun.
