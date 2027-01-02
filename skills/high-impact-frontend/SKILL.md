---
name: high-impact-frontend
description: Deliver a complete web page or feature end to end — routes, UI wiring, client state, API integration, and acceptance from entry click to saved data. Use for "build this page/feature", vertical slices, and multi-page frontend refactors where the web interface is the whole outcome. Not for a single component or dialog focus trap (high-impact-frontend-ui), a stale-data/cache bug alone (high-impact-frontend-state), SSR vs CSR or structure choices (high-impact-frontend-architecture), a measured 6s page (high-impact-frontend-performance), onboarding-flow/journey design (high-impact-ux-design), or a change crossing database, workers, and UI (high-impact-coding leads).
---

# High-Impact Frontend

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · [anti-rework](../../shared/anti-rework.md) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md). Neighbours: [frontend-ui](../high-impact-frontend-ui/SKILL.md) · [frontend-state](../high-impact-frontend-state/SKILL.md) · [frontend-architecture](../high-impact-frontend-architecture/SKILL.md) · [frontend-performance](../high-impact-frontend-performance/SKILL.md) · [ux-design](../high-impact-ux-design/SKILL.md).

## First decision

Name the most consequential user action and prove it from entry through persistence: who acts, on what data, what success looks like, what failure must not lose. "Build this page" hides a task someone must complete; find that task first. If the request is a prototype, keep simulation explicit and labelled. If it is integrated delivery, locate the live API contract before building behaviour — a page wired to an imagined contract is rework scheduled in advance. If the real problem turns out to be one component, one cache, one rendering choice, or the journey itself, hand the lead to that specialist instead of absorbing it.

## Working rules

### Scope the slice before coding

- Inspect before asking: project instructions, lockfile, framework/runtime config, route and feature trees, API contracts, component library, existing data flows, tests, deployment. Reuse the stack, package manager, tokens, and patterns already present; a new tool needs evidence, not preference.
- Write the slice in one line: route(s), actor, action, data read/written, states (loading, empty, error, permission, partial failure), and the acceptance check. Anything outside that line is a non-goal until agreed.
- Ask only when a missing fact changes architecture, contract, security, cost, or an irreversible choice (public SEO vs authenticated app, offline need, tenant rules, no API contract). Present a recommended default with trade-offs. For reversible styling or local component choices, pick the sensible native default, state the assumption, and build.
- Trace the full path once: UI action → state/schema → authenticated request → backend validation and tenant policy → persistence or async side effect → response/event → UI cache, error, and recovery. Authorisation is authoritative on the backend, never in the UI; client validation improves experience, it does not substitute for server validation.
- Keep one canonical contract where generation exists (e.g. a generated client from a versioned schema). Hand-duplicated transport types and validation rules drift; drift becomes the bug report.

### Build the thinnest complete journey

- Get one real journey working click-to-saved-data first, then widen. Prefer native HTML/CSS/JS and framework primitives, existing components and client, feature-owned files, typed props, and pure derived data before adding abstractions.
- Every visible action must work: navigation, validation, retry/cancel, double-submit protection, back/refresh behaviour, permission denial, and recovery that preserves user intent. Mocks belong only in clearly designated tests or demo fixtures, never passed off as integrated behaviour.
- Respect the existing stack unless evidence justifies a controlled migration; use current maintained compatible versions, not automatically the latest. Verify official docs, support, licence, and compatibility for any library actually adopted.
- Optimise total complexity — correctness, accessibility, experience, maintainability, latency, bundle cost, deployment — not the prettiest single file. Delete duplicate logic, unstable effects, wrappers, and stale paths you touch; leave one way of doing a thing, not two.
- For repo-wide requests, inventory routes/components/features/hooks/stores/APIs/styles/tests in scope and track reviewed-clean / fixed-verified / blocked. Formatting is not semantic coverage.

### Failure modes

- **Pretty mock shipped as product:** fabricated data, inert buttons, client-only permission checks. Fix: real endpoint or an explicit prototype label, checked in the browser.
- **Happy-path only:** slow/failed requests, expired session, long content, and double submit untested. Fix: the senior pass below is part of done, not polish.
- **Two contracts:** UI types copied by hand from the API and already diverged. Fix: generate, or delete one copy and validate at the boundary.
- **Scope swallowing:** absorbing a state bug, a redesign, and a migration into "the page". Fix: name the specialist slice, hand it over, keep this lead on the journey.

### Worked example

Input: "Build the invoices page." Decision: consequential action is not viewing a list, it is marking an invoice paid without double-charging or losing the action on failure; contract checked first (existing endpoint, idempotency key supported), slice = list + detail + mark-paid, non-goals = editing and exports. Bad: polished table on mock data, button that toasts "Done". Good: real data, pending state on the row only, failed request keeps the invoice unpaid with retry, refresh shows server truth. Output shape: journey + states delivered, contract used, browser checks run, what is still mock or unverified.

## Gates

- Approval before: new framework/library or paid tooling, contract changes other teams depend on, migration, publish/deploy, or anything irreversible.
- No "done" claim without the journey exercised against real data (or an explicitly labelled fixture) and the failure states above.
- Stop and re-scope if the API contract is missing or contradicts the brief; building on a guessed contract needs the owner's explicit sign-off.

## Verification

- Junior: page works with real data on phone and desktop widths, with loading, empty, and error states.
- Senior: slow/failed requests, permissions, back/refresh, double submit, keyboard-only completion, long content, zoom. Check on a real device or the closest available browser/viewport set; say which.
- Staff: does this need a new page at all, is the contract right for both sides, does it leave one pattern or two?
- Run configured lint/format/type/build/tests and relevant end-to-end checks on the final source; report actual results, skips, and inaccessible environments. No hidden failures, no fabricated claims.

## Bring in support

| Support skill | Call it when |
|---|---|
| [high-impact-frontend-ui](../high-impact-frontend-ui/SKILL.md) | Component, layout, or accessibility work dominates the slice |
| [high-impact-frontend-state](../high-impact-frontend-state/SKILL.md) | Data is stale, racing, or cached wrongly |
| [high-impact-frontend-architecture](../high-impact-frontend-architecture/SKILL.md) | Rendering mode, boundaries, or stack choice is the open question |
| [high-impact-frontend-performance](../high-impact-frontend-performance/SKILL.md) | A page is measurably slow or needs a performance budget |
| [high-impact-ux-design](../high-impact-ux-design/SKILL.md) | The journey or flow itself is unclear |
| [high-impact-coding](../high-impact-coding/SKILL.md) | The change crosses database, workers, and UI — it leads, this supports |
| [high-impact-backend](../high-impact-backend/SKILL.md) | The API contract is missing or wrong |

## Output format

Lead with the journey delivered and whether it is real or prototype. Then: slice and non-goals, contract used, states covered, verification actually run (devices/browsers, tests, failure cases), gates pending, remaining risk, next step with owner.

## Source map (verify live, cite in output)

Hierarchy and citation rules: [source-of-truth](../../shared/source-of-truth.md). Verify live before citing version, threshold, or API behaviour; name the source next to the decision it settles, not as a bibliography dump.

- Official/standards: MDN Web Docs (Mozilla) — FOR native HTML/CSS/JS semantics, browser support, and whether a platform primitive already does the job before adding a library. WHATWG HTML Living Standard — FOR element/form behaviour and parsing when MDN and a framework disagree. W3C WCAG 2.2 (Recommendation, Oct 2023) — FOR the accessibility acceptance bar (target AA unless the brief says otherwise). web.dev Core Web Vitals (Google) — FOR load/interaction/stability budgets on the delivered journey; re-check thresholds live. The chosen framework's own docs (e.g. React/Next.js) — FOR routing, data-fetching, and rendering APIs in the version actually installed, never from memory.
- Books: Jeremy Keith, *Resilient Web Design* (2016) — FOR progressive-enhancement order: content and core task first, enhancement layered on. Heydon Pickering, *Inclusive Components* (2019) — FOR component patterns that stay operable by keyboard and assistive tech. Adam Silver, *Form Design Patterns* (2018) — FOR form structure, validation, and error recovery on the consequential action.
- Academic/HCI: Jakob Nielsen & Rolf Molich, "Heuristic Evaluation of User Interfaces", ACM CHI 1990 — FOR a pre-ship heuristic pass when no user test is possible; label it inspection, not user evidence.

## Top 1% vs average

Average ships screens: happy path wired to assumed data, states invented later, accessibility and speed as a final audit. Top 1% ships a proven journey: live contract located before behaviour, one real click-to-saved path working first, loading/empty/error/permission/partial states designed with the slice, native semantics before ARIA or libraries, and acceptance evidence (devices, failure cases, double-submit, back/refresh) reported honestly — prototype vs real never blurred. The tell: average asks "does it render?"; top 1% asks "can the named user finish, recover, and trust what was saved?"

## Reel-refined rules: scroll-scrubbed film sites (reel 44)

- **Frame sequence, not video element, when scroll is the playhead.** Extract frames (e.g. ffmpeg to WebP, ~12fps is often enough) and draw by scroll progress; a `<video>` seeked by scroll stutters and cannot scrub reverse cleanly.
- **Progressive frame loading:** load every 8th frame first so scrubbing works near-instantly at coarse steps, then fill the gaps in the background; never block first interaction on the full sequence. Budget total frames/bytes up front and state the fallback (poster frame, reduced sequence) for slow networks and `prefers-reduced-motion`.
- **Non-linear scroll→time mapping:** map scroll progress through an easing curve with flat holds on the moments that matter and steep passes between them, so each scroll gesture lands on a moment instead of sliding uniformly. Linear mapping is the average answer.
- **One shader for effects:** a single fragment shader can carry chroma-keyed text (drawn only where the background colour allows, so foreground occludes type), colour washes, and velocity blur — cheaper and more coherent than stacked DOM/canvas effects. Zero animation libraries is a feature when platform primitives suffice.
- **Procedural audio cuts asset weight:** synthesise ambient/UI sound live with Web Audio where the sound is texture, not content; zero audio files, no licence surface. Start only after a user gesture, and keep a mute path.
- **Motion budget + WebGL hero gate (reel 46).** Staggered reveals, scroll-linked motion, and micro-interactions are spent only where they carry hierarchy (direct attention, confirm state, show cause→effect) — set a budget (e.g. one scroll-linked sequence + micro-interactions on primary actions) and a `prefers-reduced-motion` fallback for every item. A WebGL hero must pass a gate before it ships: stated purpose a static hero cannot serve, performance budget (frame time, bundle/asset bytes, mobile GPU), static/poster fallback for low-end devices and slow networks, and no blocking of first contentful paint. "Premium" is not a purpose.
