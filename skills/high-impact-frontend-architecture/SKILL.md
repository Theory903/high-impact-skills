---
name: high-impact-frontend-architecture
description: Choose frontend rendering mode, structure, and boundaries that stay maintainable — SSR vs CSR vs SSG vs islands, framework/library adoption, module and route boundaries, BFF, monorepo vs micro-frontends, migration and rollback. Use when the decision shapes many pages or teams and is expensive to reverse. Not for building a page/feature in the chosen stack (high-impact-frontend), a stale-data/cache bug (high-impact-frontend-state), component/layout/accessibility implementation (high-impact-frontend-ui), optimising a measured 6s page (high-impact-frontend-performance), or backend/system architecture beyond the frontend boundary (high-impact-system-design).
---

# High-Impact Frontend Architecture

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · [anti-rework](../../shared/anti-rework.md) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md). Neighbours: [frontend](../high-impact-frontend/SKILL.md) · [frontend-state](../high-impact-frontend-state/SKILL.md) · [frontend-performance](../high-impact-frontend-performance/SKILL.md) · [frontend-ui](../high-impact-frontend-ui/SKILL.md).

## First decision

Establish which constraint actually binds: code ownership, build time, release coordination, runtime isolation, SEO/discoverability, data freshness, or hosting limits. Each has a different remedy, and a migration rarely fixes the first three. "Should we switch framework?" is usually slow builds, unclear ownership, or one bad module wearing a strategy costume. Give the recommendation first, with the evidence that would change it. Default: keep the current stack, fix the named constraint, and if change is justified move one route or module first and measure it.

## Working rules

### Decide from the real repo, not the brochure

- Inspect the actual repository, dependency inventory, team conventions and ownership, deploy targets, release history, and the product's real pages. Distinguish an existing-code decision from greenfield; they have opposite defaults.
- Check official docs for installed and target versions, maintenance/support horizon, required integrations, licensing, runtime/hosting fit, and security posture before recommending any stack or library. Product names are candidates, not fixed recommendations; never install or switch on preference alone.
- Ask only when a material unknown changes the answer: public SEO vs authenticated app, freshness, independent team releases, browser/offline support, budget, irreversible migration. Low-risk and reversible: use existing compatible primitives and proceed.
- Record the decision proportionately: requirements and non-goals, hard constraints, viable alternatives considered, decision and why, operational cost, rollout/rollback, verification. A short note for small choices; an ADR for consequential boundaries, following repo convention. Name the road not taken and what would reopen it.

### Structure: modular first

- Start from a modular single application or the existing app. Structure by feature where scale justifies it: route shell, domain features, shared primitives, typed API boundary. Respect framework conventions; arbitrary folders, generic "services" layers, and indirection without a second caller are cost without benefit.
- Boundaries must be enforceable, not aspirational: import rules, package boundaries, or lint checks that fail when a feature reaches into another's internals. A boundary only in a diagram will be crossed within a quarter.
- Choose rendering per route and data, not per ideology: static, server-rendered, client-rendered, streamed, or islands where the framework supports it. Public, indexable, slow-changing content leans static/server; authenticated, highly interactive, personalised surfaces lean client with server data. State cache scope explicitly per route; no secrets in client code or bundles, ever.
- A BFF earns its place by aggregating, shaping, or securing calls the browser should not make directly — not by proxying one-to-one. Agree backend authorisation, generated contracts, cookie/credential boundaries, and failure behaviour across the seam; do not duplicate domain logic in the frontend.

### Micro-frontends and monorepos: the expensive doors

- Choose micro-frontends only when measurable cross-team release-autonomy or domain-ownership constraints cannot reasonably be solved with modular code or shared packages. Require, before committing: independent deployment and contracts, routing/auth/design-system strategy, compatible shared dependencies, error boundaries, integration tests, observability, version-skew handling, and rollback.
- A monorepo does not imply micro-frontends, and multiple frontend apps do not necessarily need runtime federation. Starting-point threshold, to be tested against the org: if one team can release the whole frontend on the cadence the business needs, federation is overhead looking for a problem.
- Migrations are strangler-shaped: one route/module, measured against the constraint that justified it (build time, release lead time, defect rate), with a rollback path and a stop rule if the measure does not move.

### Failure modes

- **Migration as therapy:** framework switch to fix ownership or build pain it cannot fix. Fix: name the constraint, measure it, cheapest remedy first.
- **SSR everywhere / CSR everywhere:** one rendering mode forced on routes with opposite needs. Fix: per-route decision table.
- **Federation by fashion:** runtime composition, version skew, and duplicated dependencies bought without independent-release need. Fix: modular monolith with enforced boundaries.
- **Boundary theatre:** folders named by domain, imports crossing freely. Fix: enforce mechanically or stop claiming the boundary.
- **BFF as proxy:** extra hop, extra deploy, no aggregation or security gain. Fix: delete it or give it a real job.

### Worked example

Input: "Should we move our dashboard from CSR to SSR? It feels slow and SEO matters." Decision: split the claim — dashboard is authenticated (SEO irrelevant there), marketing pages are public (SEO real, currently CSR). Bad: migrate the whole app to SSR, inherit hydration and cache complexity everywhere. Good: prerender/server-render public routes only, keep the dashboard client-rendered, measure public-route indexing and load before/after, record the per-route table and the evidence that would reopen it. Output shape: constraint named, options with costs, decision + rejected alternative, one-route rollout, rollback, measure.

## Gates

- Approval before: framework/library adoption, rendering-mode change on public routes, federation, BFF introduction, or any migration with user-visible risk.
- No architecture claim from a diagram alone: build, deploy, navigation, auth, and failure recovery must be exercised on the chosen shape.
- A decision without a rollback path and a reopening trigger is not finished.

## Verification

- Junior: the choice fits installed versions, official guidance, and the actual pages.
- Senior: migration cost, version skew, auth and routing across boundaries, SEO/indexing on public routes, cache scope, rollback rehearsed or at least walked through.
- Staff: which decision is hard to reverse and can it wait; does the structure match how teams really work; what does it cost in two years?
- Verify in a real browser and real deploy target where the boundary is runtime (hydration, routing, auth redirects), not only in build output; report unresolved constraints plainly.

## Bring in support

| Support skill | Call it when |
|---|---|
| [high-impact-frontend-performance](../high-impact-frontend-performance/SKILL.md) | Rendering or bundle claims need measurement before deciding |
| [high-impact-frontend](../high-impact-frontend/SKILL.md) | The chosen shape must be proven by building a real feature in it |
| [high-impact-frontend-state](../high-impact-frontend-state/SKILL.md) | Data ownership/cache scope across the boundary is the hard part |
| [high-impact-system-design](../high-impact-system-design/SKILL.md) | The binding limit is server capacity or system boundaries |
| [high-impact-codebase-refactor](../high-impact-codebase-refactor/SKILL.md) | The chosen boundary requires moving many modules safely |
| [high-impact-seo](../high-impact-seo/SKILL.md) | Public-route rendering choices hinge on search evidence |

## Output format

Lead with the recommendation and the binding constraint. Then: per-route/boundary decision table, alternatives rejected and why, cost and migration shape, rollout/rollback, verification run, evidence that would change the decision.

## Source map (verify live, cite in output)

Hierarchy and citation rules: [source-of-truth](../../shared/source-of-truth.md). Rendering/framework capabilities move fast: verify live in the installed version's docs and cite the source beside each boundary decision.

- Official/framework docs: Next.js docs and React docs (react.dev, Server/Client Components) — FOR what runs on server vs client, what ships as JS, and serialisation limits at the boundary, in the version in use. web.dev (Google), incl. Core Web Vitals — FOR measuring whether a rendering choice actually helps LCP/INP/CLS instead of assuming SSR/SSG/RSC wins. MDN Web Docs — FOR platform capabilities (workers, storage, caching) that may remove the need for a framework feature. The incumbent stack's own docs/lockfile — FOR the real constraints (versions, deploy target) before proposing migration.
- Books: Luca Mezzalira, *Building Micro-Frontends* (2021) — FOR split/composition/routing/communication decisions and when micro-frontends are not worth it. Mark Richards & Neal Ford, *Fundamentals of Software Architecture* (2020) — FOR naming architectural characteristics and trade-off analysis over style fashion. Neal Ford, Mark Richards, Pramod Sadalage & Zhamak Dehghani, *Software Architecture: The Hard Parts* (2021) — FOR coupling/decomposition analysis when splitting a frontend monolith.
- Academic/venue: no canonical paper settles rendering mode; treat conference/blog claims as hypotheses and settle them with measurement on the actual routes (see web.dev above) — say so in output rather than citing folklore.

## Top 1% vs average

Average picks the fashionable shape (SPA everywhere, SSR everywhere, micro-frontends by default) and discovers hydration, bundle, and team-coupling costs in production. Top 1% decides per route/boundary from the binding constraint — freshness, SEO, interactivity, team ownership, deploy independence — records alternatives rejected and why, prices migration and rollback, and names the evidence that would reverse the call. The tell: average defends a stack; top 1% defends a trade-off table and can point to the measurement behind each row.
