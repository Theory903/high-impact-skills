---
name: high-impact-frontend-architecture
description: "Choose a framework, rendering mode, module boundary, frontend library or deployment architecture. Use for SSR, CSR, SSG, islands, BFF, monorepos, micro-frontends, Module Federation, independent team releases or migrations. Not for debugging cached data (use high-impact-frontend-state)."
---

# High-Impact Frontend Architecture

## First decision
Establish whether the constraint is code ownership, build time, release coordination or runtime isolation. Each has a different remedy. Give the recommendation first, including the evidence that would change it. See [Library adoption and micro-frontend decisions](references/decision-guide.md) for edge cases and worked examples.

## Think it through
Do this quietly before acting. Scale it to the task: seconds for a one-line fix, real effort for a costly or hard-to-reverse choice. Show the conclusion and its reason, not the steps.

1. **Real problem.** Work out what the person needs to be true when you finish, and why now. If the request is a proposed fix, check it against the cause.
2. **Evidence.** Look at the real repository, build, team ownership and release history before forming a view. Know which parts you saw and which you assume.
3. **Paths.** Consider different kinds of answer, including doing nothing, removing something or reusing what exists. For an obvious small task, skip this.
4. **Shortest complete path.** Take the one with the fewest moving parts that fully solves the problem, including its failure cases. Short never means dropping a check that protects people, money or data.
5. **Prove it.** Try to break your own answer, then check it against step 1. If the evidence disagrees, change the answer.

**What the request may hide:** "Should we switch framework?" is often about slow builds, unclear ownership or one bad module. A migration rarely fixes those.

**Shortest path here:** Keep the current stack and fix the named constraint. If a change is justified, move one route or module first and measure it.

Pass all three levels before you finish. Raise only what changes the result; do not widen the scope on your own.

- **Junior, is it right?** The choice fits the installed versions, official guidance and the actual pages.
- **Senior, will it hold?** Migration cost, version skew, auth and routing across boundaries, SEO, caching and rollback.
- **Staff, is it the right thing?** Which decision is hard to reverse, and can it wait? Does the structure match how teams really work, and what will it cost in two years?

## Bring in support
This skill leads and owns the result. Call a supporting skill only when its condition is true; most small tasks need none.

| Support | Call it when |
|---|---|
| `high-impact-frontend-performance` | Rendering or bundle size needs measuring |
| `high-impact-system-design` | The limit is on the server or in capacity |
| `high-impact-codebase-refactor` | The chosen boundary requires moving many modules |

Load it by name with your skill tool, or read `../<skill-name>/SKILL.md`. Give it one specific question and what you already know, use its answer, then return here. If the main problem turns out to belong to it, say so and let it lead. A supporting skill does not call the lead back or start its own chain. If another installed skill fits a specific tool or file type better, use that; if a skill is missing, continue with the rules here.

## Working rules
Read [architecture and stack decisions](references/architecture-decisions.md). Treat its product names as candidates, not fixed latest-version recommendations. For any real stack selection check the existing project, official docs for installed/target versions, maintenance/support, required integrations, licensing, deploy/runtime and security. Do not install or switch libraries merely on preference. Prefer simplest architecture satisfying current requirements; preserve existing working architecture unless there is concrete evidence.

## Decision workflow

- Inspect actual repo, team conventions, dependency inventory, deploy targets and user product; distinguish existing-code choice from greenfield. Ask when material unknowns affect SEO/rendering, data freshness, teams and independent releases, runtime/hosting, compatibility, security, budget or irreversible migration. If low-risk/reversible, use existing compatible primitives and proceed.
- Record requirements and non-goals, hard constraints, viable alternatives, decision and why, operational costs, evidence, rollout/rollback and verification. For small choices use a short note; use ADR for consequential boundary decisions following repo convention.
- Start from modular frontend or existing single application; structure by feature where scale justifies, with route shell, domain feature, shared primitives and typed API boundary. Respect framework conventions; avoid arbitrary folders, generic services and unnecessary layers.
- Choose rendering per route and data: static, server-rendered, client-rendered, streamed or islands where the target framework supports it. Keep client/server boundaries, explicit cache scope, no secrets in client.
- Choose micro-frontends only when measurable cross-team release autonomy/domain ownership constraints cannot reasonably be solved with modular code or packages. Require independent deployment/contracts, routing/auth/design system, compatible shared deps, error boundaries, integration tests, observability, version skew and rollback. Monorepo alone does not mean MFE; multiple FE apps do not necessarily need runtime federation.
- For full-stack, agree backend authorization, generated contracts, BFF only where needed, cookie/credential boundaries, server-only secrets, API failure and cache behavior. Don't duplicate domain logic in frontends or create a BFF merely to proxy requests.
- If asked to implement, deliver on current verified stack; don't stop at options. Test deploy/build and actual navigation, runtime boundary, auth, failure recovery and upgrade compatibility. Report unresolved constraints, never claim finished from architecture diagram alone.
