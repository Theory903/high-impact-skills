---
name: high-impact-frontend-architecture
description: "Choose a framework, rendering mode, module boundary, frontend library or deployment architecture. Use for SSR, CSR, SSG, islands, BFF, monorepos, micro-frontends, Module Federation, independent team releases or migrations. Not for debugging cached data (use high-impact-frontend-state)."
---

# High-Impact Frontend Architecture

## First decision
Establish whether the constraint is code ownership, build time, release coordination or runtime isolation. Each has a different remedy. Give the recommendation first, including the evidence that would change it. See [Library adoption and micro-frontend decisions](references/decision-guide.md) for edge cases and worked examples.

Read [architecture and stack decisions](references/architecture-decisions.md). Treat its product names as candidates, not fixed latest-version recommendations. For any real stack selection check the existing project, official docs for installed/target versions, maintenance/support, required integrations, licensing, deploy/runtime and security. Do not install or switch libraries merely on preference. Prefer simplest architecture satisfying current requirements; preserve existing working architecture unless there is concrete evidence.

## Decision workflow

- Inspect actual repo, team conventions, dependency inventory, deploy targets and user product; distinguish existing-code choice from greenfield. Ask when material unknowns affect SEO/rendering, data freshness, teams and independent releases, runtime/hosting, compatibility, security, budget or irreversible migration. If low-risk/reversible, use existing compatible primitives and proceed.
- Record requirements and non-goals, hard constraints, viable alternatives, decision and why, operational costs, evidence, rollout/rollback and verification. For small choices use a short note; use ADR for consequential boundary decisions following repo convention.
- Start from modular frontend or existing single application; structure by feature where scale justifies, with route shell, domain feature, shared primitives and typed API boundary. Respect framework conventions; avoid arbitrary folders, generic services and unnecessary layers.
- Choose rendering per route and data: static, server-rendered, client-rendered, streamed or islands where the target framework supports it. Keep client/server boundaries, explicit cache scope, no secrets in client.
- Choose micro-frontends only when measurable cross-team release autonomy/domain ownership constraints cannot reasonably be solved with modular code or packages. Require independent deployment/contracts, routing/auth/design system, compatible shared deps, error boundaries, integration tests, observability, version skew and rollback. Monorepo alone does not mean MFE; multiple FE apps do not necessarily need runtime federation.
- For full-stack, agree backend authorization, generated contracts, BFF only where needed, cookie/credential boundaries, server-only secrets, API failure and cache behavior. Don't duplicate domain logic in frontends or create a BFF merely to proxy requests.
- If asked to implement, deliver on current verified stack; don't stop at options. Test deploy/build and actual navigation, runtime boundary, auth, failure recovery and upgrade compatibility. Report unresolved constraints, never claim finished from architecture diagram alone.
