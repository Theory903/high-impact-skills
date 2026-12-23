# Architecture and stack selection dictionary

These are decision heuristics, not a popularity ranking or current-version capability guarantee. For real selection verify target capabilities/versions, peer compatibility, support/security runway, accessibility, license, hosting limits, and benchmarks where consequential. Prefer existing installed tools over additions absent a demonstrable gap.

## Clarification gate

| Question | Ask if | Otherwise |
|---|---|---|
| Product: public content, authenticated B2B SaaS, consumer e-commerce, internal tool | Unknown and rendering/SEO/access matters | Infer from route/auth/product |
| Existing framework, package manager and build/deploy | Unavailable and choosing alters compatibility | Read lockfile/config first |
| SEO, localization, content freshness, personalization | Determines page strategy | Keep route defaults |
| Offline, native hardware, supported browsers/devices | Requires PWA/native or fallback | Responsive web default |
| Traffic, device/latency, data volume | Impacts capacity, rendering, virtualization | Choose simple bounded path, measure |
| Team skills/ownership/independent deployment | Architecture/migration depends on answer | Existing skills/conventions |
| Auth/session/tenant/regulatory constraints | Unknown trust boundary or sensitive data | Trace backend/auth config; fail closed |
| Paid licenses or irreversible migrations | Budget/change approval needed | Native/existing free compatible alternative |
| Design system/branding | Missing and substantially impacts visual identity | Match existing tokens or sensible accessible design |

## Framework/build selection

| Candidate | Consider when | Avoid or reject when |
|---|---|---|
| Plain HTML/CSS/JS, template rendering | Small site/widget/simple server-rendered forms | Rich stateful app needs structured tooling |
| React + Vite (or existing bundler) | Client-heavy authenticated SPA or admin, React team, backend separate | Requires extensive public SEO/SSR and no plan for it |
| Next.js | React team with public + authenticated routes or server/hybrid features and compatible host | Adds unnecessary server runtime/complexity for static SPA; verify output/hosting constraints |
| Vue + Vite | Team knows Vue; reactive modular SPA | Unnecessary migration from healthy existing stack |
| Nuxt | Vue with SSR/SSG/hybrid or full-stack integration | Simpler static app suffices |
| Angular | Established Angular team; structured enterprise application, integrated conventions and DI | Simple low-complexity site; team/support mismatch |
| Svelte / SvelteKit | Existing Svelte expertise; lightweight reactive app or hybrid product | Critical ecosystem/integration or team constraints unmet |
| Astro | Content/docs/marketing with selective interactivity/islands | Highly interactive stateful app across whole page unless justified |
| Solid / SolidStart | Fine-grained reactive workload, team expertise and required libraries verified | Adoption cost outweighs tested gain |
| Remix / React Router framework mode | Existing route/data conventions or app requirements align with supported version | Don't introduce parallel routers or assume current product naming/version |
| Web Components / Lit | Portable design system or embeddable elements across frameworks | Normal feature components in one framework where native is simpler |
| PWA/service worker | Proven offline/installability requirements and supported browsers | No offline requirement; avoid cache/security complexity |
| React Native/Expo, Flutter, native mobile | Product explicitly needs native distribution/device integration | Responsive browser suffices; separate lifecycle and platform tests required |
| Electron/Tauri | Desktop integration or offline filesystem requirements verified | Browser app sufficient |
| Vite/framework-native build | Modern compatible supported toolchain | Repo already has necessary compatible bundler; migration not justified |
| npm/pnpm/yarn/bun | Existing lockfile/runtime; choose one for greenfield based on team/CI compatibility | Mixing lockfiles or silently switching package managers |

## Rendering by route

| Strategy | Fit | Cost/risk |
|---|---|---|
| CSR | Private app/dashboard, interaction-oriented UI, separate API | Initial JS/network, loading/error, SEO for public pages |
| SSG | Docs/content that changes at build time | Staleness, build/rebuild time, personalization limits |
| SSR | Request-specific public HTML/SEO or dynamic server data | Server cost, latency, hydration, cache/user isolation |
| Incremental revalidation/hybrid | Public content needs bounded freshness | Framework/host semantics, invalidation and stale content |
| Islands/progressive enhancement | Mostly content, selective interactive features | Boundary and cross-island state complexity |
| Server components/streaming | Framework-supported server-first data/rendering when useful | Serialization boundaries, client interactivity, cache policy, deployment |
| SPA shell + server API/BFF | Backend owns policies; frontend interactive | Auth, credentials, request errors, CORS/CSRF as applicable |
| Per-route mix | Mixed public marketing and SaaS | Keep coherent runtime, auth and routing boundaries |

## Architecture ladder

1. Feature-local components in one deployable app. Scale with feature modules and explicit dependency direction; shared primitives only when true reuse.
2. Shared workspace/monorepo packages for actual reused tokens, generated contracts, UI components or utilities; preserve dependency graph and package/version policy. Nx/Turborepo or native workspaces only when repo scale/build needs justify them.
3. Separate route-level apps owned/deployed independently (e.g. public site vs dashboard) if natural product/security/release boundaries. Cross-app navigation, shared auth contracts and tokens; do not force shared runtime.
4. Micro-frontends: independently deployed domain slices composed by shell or routing. Consider runtime Module Federation, single-spa, framework-specific compositions or web components only after actual independent ownership requirements and platform/tool compatibility are verified. Compare route-level composition first.

### Micro-frontend decision gate

Proceed only when named separately owned business domains need independent release cadence, code/operational ownership is stable, integration and release coupling are a concrete bottleneck, shared UX/auth/navigation/contracts can be governed, and operational maturity supports independent deploy/rollback. Quantify costs: duplicate runtime, version skew, bundle/latency, cross-app state, security surface, typing, observability, integration tests and local developer tooling. Reject default MFE for a small team, cosmetic folder separation, a single deployment cadence, unresolved boundaries, or because the backend uses microservices. A modular frontend can consume many services; backend microservices do not imply micro-frontends.

If used, choose composition point (route, build, runtime) deliberately; shell owns routing/session/navigation/error boundaries; remotes own features and typed events/contracts not shared mutable state. Define compatibility policy, CSS/token isolation, accessibility, auth scopes and remote origins, CSP, asset integrity controls where supported, fallback loading, timeout, remote outage, versioned contracts, contract/E2E tests and per-app rollback. Avoid blindly sharing framework singletons across incompatible versions. Test integration, no network, auth expiry, version skew and standalone deploy.

## Cross-stack and deployment

- Prefer direct typed backend access from frontend or framework server boundary suitable for auth. Introduce BFF only for server-only tokens, client-specific aggregation/orchestration, protocol translation or trust boundary. Authoritative business logic/authorization remains backend; avoid redundant proxy layer.
- Same-origin vs cross-origin, CDN/CDN edge vs server/containers/serverless: decide by target runtime, session security, caching, data locality, latency and operations. Never cache personalized/tenant data in public cache. Static hosting is sufficient for static/CSR if requirements align; SSR needs compatible runtime/host.
- Use native framework routing, layouts and error boundaries; separate client/server modules clearly. Use strict TypeScript, generated API contract when available, existing lint/test config, feature-based boundaries, tokens, one source of truth for config and environment validation.
- Document decision with requirement, chosen option, alternatives rejected and why, current version evidence, adoption/migration/rollback, testing and measurable success. Do not over-engineer with CQRS, DDD, micro-frontends, monorepos or a state library when feature needs don't justify them.
