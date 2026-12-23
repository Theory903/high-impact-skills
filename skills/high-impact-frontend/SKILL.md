---
name: high-impact-frontend
description: "Deliver a complete web feature spanning routes, UI, state and API integration. Use for full frontend builds, full-stack vertical slices and multi-page frontend refactors. Prefer a focused specialist for isolated framework selection, cache bugs, component work or profiling. Not for a single component (use high-impact-frontend-ui); a single cache bug (use high-impact-frontend-state)."
---

# High-Impact Frontend

## First decision
Choose the most consequential user action and verify it from entry through persistence. For a prototype request keep simulation explicit. For integrated delivery locate the live contract before building behavior. See [End-to-end acceptance for a web feature](references/decision-guide.md) for edge cases and worked examples.

Deliver actual working UI and API behavior, not just a pretty mock, fabricated data, lint pass or scaffold. Optimize total product complexity: correctness, accessibility, user experience, maintainability, latency, bundle/runtime cost and deployment. Follow user design/assets and project instructions. Respect existing stack unless evidence justifies controlled migration. Use current maintained compatible versions, not automatically latest; verify official documentation, support policies, license and integration compatibility for actual library decisions.

## Scope and specialist routing

Read project instructions, lockfile, runtime and framework configuration, route and feature trees, API contracts, component library, data flows, tests and deployment. Identify current ownership and real requirement. For focused tasks load only applicable specialist names; find them in installed skill catalog or personal skills checkout by frontmatter. Do not assume calling a skill spawns an agent.

| Task | Specialist |
|---|---|
| Stack choice, page rendering, routing, module boundaries, BFF or micro-frontends | high-impact-frontend-architecture |
| State, server cache, query keys, API clients, forms, auth integration, offline and real-time | high-impact-frontend-state |
| Design system, components, CSS, responsiveness, tables, visual and accessibility | high-impact-frontend-ui |
| Runtime performance, browser security, testing, SEO, observability and release | high-impact-frontend-performance |
| Whole-repo semantic refactor | high-impact-codebase-refactor |
| Branch simplification, contracts and DSA | high-impact-control-flow / high-impact-system-design |
| Backend APIs, tenant auth, transactions and queues | high-impact-backend |
| Final cross-stack typing, tests and quality | high-impact-quality |

Use [Frontend Problem Index](references/frontend-problem-index.md) for symptom-to-pattern matching. For full-stack, trace UI route/action → state/schema → authenticated request → backend validation/tenant policy → persistence/async side effects → response or event → UI cache, error and recovery. Keep business authorization authoritative in backend, not UI. Keep one canonical shared contract where appropriate (e.g. generated OpenAPI client from versioned backend schema); never manually duplicate transport types and drift-prone validation rules when generation is available. Client validation improves UX but never substitutes for backend validation.

## Clarify or proceed

1. Inspect existing project and user brief first; don't ask for information already inferable from sources. Reuse framework, package manager, deployment, component patterns and design tokens.
2. Ask only if missing information materially changes architecture, contract, security, scope, costs or irreversible decisions. Present a short recommended default and alternatives with tradeoffs. Examples: public SEO vs authenticated SPA; supported browsers/mobile/offline; regulatory/tenant constraints; independent release needs/teams; hosting/runtime constraints; API contract not available; user's design/branding not inferable; migration or third-party paid tooling approval.
3. For reversible styling, local component choices, familiar existing libraries or clear constraints, choose sensible native defaults, state assumptions briefly, implement. If blocked on one decision, continue independent work. Do not ask a menu of what to do next during active implementation.
4. When truly greenfield, compare at most the viable candidates against explicit weighted criteria: requirements, team skill, ecosystem/maintenance, SSR/SEO, bundle/runtime, deploy/operations, accessibility and interoperability. Choose one with reasons and rejection criteria. Avoid automatic framework upgrades, multiple overlapping tools or switching proven code purely for preference.

## Execution and definition of done

- Define user journeys and acceptance cases; implement real data, navigation, actions, validation, empty/loading/error/permission/partial-failure states, retry/cancel semantics and responsive layouts. Use mocks only in clearly designated tests/demo fixtures and never pass them off as integrated behavior.
- Prefer native HTML/CSS/JS and framework primitives before abstractions. Feature-owned files, typed props, pure derived data, well-scoped state and existing design system; eliminate duplicate logic, unstable effects, wrappers and stale paths. Use type-safe contracts and precise errors. Optimize actual bottlenecks not decorative file edits.
- For repo-wide requests inventory all authored routes/components/features/hooks/stores/APIs/styles/tests/config in scope, track reviewed-clean/fixed-verified/blocked, work through safe findings with regression tests; formatting does not count as semantic coverage.
- Validate user journeys in browser where available at relevant viewport sizes, keyboard and assistive semantics, real API integration, network failure, auth and route handling. Run configured lint/format/type/build/tests and appropriate E2E on final source; no hidden failures or fabricated claims. Assess performance with measurements as warranted.
- Report stack decisions, concrete changes, actual verification, inaccessible environments and remaining risk. Do not publish/deploy without authorized scope.
