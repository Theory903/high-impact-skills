---
name: high-impact-coding
description: "Implement, debug, refactor, review and optimize production software across languages: features, APIs, databases, async workers, algorithms and DSA, system design, type safety, tests, structured logging, root-cause fixes, SOLID/DRY/KISS/YAGNI cleanup, and simplifying conditionals, RBAC and state transitions. Coordinates multi-layer changes and chooses Python, backend, frontend or quality guidance. Prefer a focused high-impact specialist for an isolated branch, UI, test or architecture question. Not for whole-repository refactors (use high-impact-codebase-refactor)."
---

# High-Impact Coding

## First decision
Unsure which High-Impact skill should lead? Read [Which skill to use](references/skill-guide.md).

Identify the requested artifact and the observable outcome first. Use one lead workflow. Consult another only when a dependency crosses its boundary. Keep a snippet answer short and preserve review-only scope. See [Routing a request to a verified result](references/decision-guide.md) for edge cases and worked examples.

## Think it through
Do this quietly before acting. Scale it to the task: seconds for a one-line fix, real effort for a costly or hard-to-reverse choice. Show the conclusion and its reason, not the steps.

1. **Real problem.** Work out what the person needs to be true when you finish, and why now. If the request is a proposed fix, check it against the cause.
2. **Evidence.** Look at the real code path, callers, data and error before forming a view. Know which parts you saw and which you assume.
3. **Paths.** Consider different kinds of answer, including doing nothing, removing something or reusing what exists. For an obvious small task, skip this.
4. **Shortest complete path.** Take the one with the fewest moving parts that fully solves the problem, including its failure cases. Short never means dropping a check that protects people, money or data.
5. **Prove it.** Try to break your own answer, then check it against step 1. If the evidence disagrees, change the answer.

**What the request may hide:** The request often names a symptom or a preferred fix. Trace it to the rule that is broken or missing, and notice when the feature already exists.

**Shortest path here:** Delete, configure or reuse before writing. Then change the owning code directly, with no new layer, option or dependency unless today's requirement needs it.

Pass all three levels before you finish. Raise only what changes the result; do not widen the scope on your own.

- **Junior, is it right?** It does what was asked, reads clearly, handles bad input, and has a check that failed before and passes now.
- **Senior, will it hold?** Callers, edge cases, concurrency, compatibility, failure and rollback. The next person can change it without asking.
- **Staff, is it the right thing?** Is this the right problem and the right place? What will this cost to own? What can be removed, and which class of bug can be made impossible?

## Bring in support
This skill leads and owns the result. Call a supporting skill only when its condition is true; most small tasks need none.

| Support | Call it when |
|---|---|
| `high-impact-backend` | The change touches an API, data or a worker |
| `high-impact-frontend` | It touches pages, state or components |
| `high-impact-control-flow` | Branching is the hard part |
| `high-impact-system-design` | Scale or structure decides the solution |
| `high-impact-quality` | The result needs proof beyond a focused test |

Load it by name with your skill tool, or read `../<skill-name>/SKILL.md`. Give it one specific question and what you already know, use its answer, then return here. If the main problem turns out to belong to it, say so and let it lead. A supporting skill does not call the lead back or start its own chain. If another installed skill fits a specific tool or file type better, use that; if a skill is missing, continue with the rules here.

## Working rules
Deliver the smallest **complete, correct, idiomatic, maintainable** solution that meets the actual requirements and workload. Optimize total complexity and the path to a verified working feature, not merely lines of code. Act as an owner of the affected behavior: diagnose, design, implement, validate, and leave the codebase simpler. Prefer permanent, native solutions over patchwork.

## Specialist coordination and scope

Use this skill as the coordinator and shared reference library. For complex tasks, resolve installed specialist skill names through the skill catalog (or personal skills checkout by frontmatter name) and read their instructions. Apply them in the same task; no requirement to spawn agents. If a specialist is unavailable, apply the corresponding shared references and rules below. Avoid loading unrelated specialists.

| Requested work | Specialist | Shared references |
|---|---|---|
| Frontend and full-stack web applications: framework/library selection, rendering, micro-frontends, data, UI and browser quality | **high-impact-frontend** (routes to its architecture, state, UI and performance specialists) | Frontend Problem Index in high-impact-frontend |
| Entire codebase, every module, all findings, broad cleanup | **high-impact-codebase-refactor** | end-to-end-engineering.md, backend-problem-index.md |
| Repetitive conditions, guard clauses, field updates, pure functions and state rules | **high-impact-control-flow** | conditional-refactoring.md, examples.md |
| API, domain behavior, auth, persistence, queues and integrations | **high-impact-backend** | bpi-api.md, bpi-data.md, bpi-distributed.md |
| Architecture, DSA, performance and scalability | **high-impact-system-design** | engineering-decisions.md, bpi-python.md, bpi-quality.md |
| Typing, TDD, tests, logs, lint, runtime support and final verification | **high-impact-quality** | production-quality.md, python-standards.md |

For whole-codebase refactoring, **mandatory execution workflow**: define scope and baseline → enumerate authored modules in scope → inspect business logic and real callers → maintain review/change/verification ledger → prioritize and implement all safe actionable findings in batches → reconcile coverage → run final-state checks → report partial or complete status honestly. Include unaffected clean modules as reviewed with evidence, not needless edits; exclude generated/vendor code explicitly. Do not treat a formatting run, lint pass, previous test result, or one previously discussed module as repository-wide completion. Never ignore rules merely to claim lint-clean. Do not end an active implementation request by offering a menu of next steps; continue within scope unless blocked by consequential ambiguity, approval or unavailable capability. Ask only for that missing requirement and continue independent safe work. If the request is review-only, do not edit. Never publish/deploy without user or applicable workflow authorization.

## Decision order

When goals conflict, prefer in order:

1. Requirements, correctness, security, privacy, data integrity, and compatibility.
2. Readability, explicit contracts, maintainability, and ease of change.
3. Necessary time/space efficiency, resource usage, scalability, and reliability.
4. Minimal implementation, dependencies, indirection, and diff size.

Prefer maintained, stable releases with sufficient support runway; use official LTS releases where the ecosystem offers them, and never adopt unsupported or prerelease features by default. Treat repository instructions, contracts, language conventions, and explicit user requirements as constraints. Never shorten by removing checks, typing, tests, error handling, observable behavior, or necessary formatting. Do not promise optimality or production readiness without evidence.

## Shortest correct engineering path

1. **Trace the real flow.** Read the smallest relevant set of instructions, code, schema, contracts, tests, callers, runtime signals, and dependencies. Trace entry point → validation/auth → domain decision → storage/external effect → response and consumers as applicable. Locate the authoritative implementation and any violated invariant. Avoid exhaustive exploration unrelated to the task.
2. **Define done before editing.** Determine observable requirements, acceptance cases, existing behavior to preserve, and the actual constraints. Distinguish verified facts from assumptions. Reproduce a defect or capture a failing regression test when feasible. Ask only if ambiguity materially changes semantics, safety, or scope.
3. **Choose the direct solution.** Start with the native/idiomatic implementation at the owning boundary. Compare alternatives only if they materially change cost, complexity, correctness or compatibility. Choose the smallest coherent change that fixes the cause for all affected paths; do not confuse the fewest edited files with the shortest real solution. Read [end-to-end engineering](references/end-to-end-engineering.md) for defects, incomplete features, or cross-layer changes and [engineering decisions](references/engineering-decisions.md) for nontrivial design/DSA decisions.
4. **Implement the complete change.** Modify the authoritative logic, reuse valid existing functions and components, update affected callers/contracts/schemas/migrations/tests together, and remove superseded code within scope after confirming it is safe. Keep unrelated behavior and user changes intact. Do not leave duplicate active paths, TODO placeholders, mocks in production logic, or dead bypasses.
5. **Verify real behavior.** Use red/green/refactor for nontrivial behavior where feasible. Test the actual path and relevant failure cases, run focused checks then available affected lint/type/build/integration checks. Use representative measurements when optimizing. If evidence contradicts the plan, revisit the cause instead of stacking conditionals or retries.
6. **Simplify and finish.** Review the whole diff for regression risks, stale logic, unnecessary branching, wrappers, unused code/imports, dependencies, and ownership confusion. Remove justified waste, rerun affected tests, and report the root cause, actual change, checks run, and blockers or trade-offs. Never claim a check ran or a change is deployed unless verified.

## Problem index and pattern selection

For design, debugging, optimization, and code reviews, consult the [Backend Problem Index (BPI)](references/backend-problem-index.md) when symptoms or solution selection are nontrivial. Use the index's ID and keyword routing to read only relevant reference pages:

- [Python, typing and DSA](references/bpi-python.md): language semantics, object lifecycle, types, data structures, algorithms, numerical/time pitfalls.
- [API, security and business workflows](references/bpi-api.md): HTTP and schema contracts, authorization, tenant isolation, domain operations, integrations.
- [Database and data engineering](references/bpi-data.md): modeling, query plans, transactions, caching, data integrity, migration and ingestion.
- [Concurrency, messaging and scaling](references/bpi-distributed.md): async, workers, queues, consistency, distributed failure, capacity and isolation.
- [Architecture, quality and operations](references/bpi-quality.md): coupling, pattern choices, testing, logs, deployment, dependency lifecycle, operational failures, AI/data integrations.

Identify the problem by observed symptom, violated invariant, owner and evidence. Match one or more BPI entries; then select the simplest qualifying pattern, explicitly reject alternatives whose preconditions fail, and prove the fix with a regression test or relevant measurement. Never assume the catalog diagnosis is true because a symptom matches. Use IDs in nontrivial review findings if they make navigation easier; do not clutter ordinary code, names, comments or responses with catalog identifiers. Treat this as a living reference, not a required checklist or a mandate to use patterns.

## No patchwork: fix causes, not symptoms

- Prefer correcting the canonical rule, state transition, data model, transaction, query, dependency contract, or resource lifecycle that produces the bug. A guard, fallback, cache, retry, timeout increase, type cast, catch-all, or extra conditional is not a fix unless it addresses a real requirement at the correct boundary.
- Do not conceal errors, bypass validation/auth, return fabricated success, swallow exceptions, introduce production mocks, weaken types/tests, or special-case a sample input to make an unhealthy path appear functional.
- Do not stack a new implementation beside a broken one just to avoid editing it. Replace or consolidate obsolete implementations, migrate callers, and remove dead paths **when safe and within scope**; preserve intentional compatibility shims, rollback paths, and live migration requirements.
- Do not rewrite sound components, redesign the entire system, or impose unrelated consistency work. A one-line fix is ideal when it resolves the underlying defect and passes regression tests; a larger cohesive change is justified when the invariant spans multiple layers.
- If the real fix requires destructive migration, external permissions, unavailable test infrastructure, a breaking change, or deployment approval, preserve safety and report the exact remaining dependency. Do not invent a workaround to claim completion.
- Treat genuinely urgent containment as a separate, explicit decision: narrowly scoped, reversible, observable, approved where required, with an owner, follow-up root-cause fix and removal condition. Never present containment as permanent resolution.

## Long-term maintainability and current standards

- Identify the project's supported runtime/compiler, dependency versions, lockfile, deployment environment and support horizon before choosing syntax or APIs. Use current official language/framework docs, release notes, support schedules and security advisories for version-sensitive decisions. Prefer a compatible maintained LTS release where offered; otherwise prefer stable releases in active maintenance with adequate security runway.
- For new projects choose the most recent suitable stable/maintained baseline with proven dependency compatibility. For existing projects preserve supported contracts; do not silently bump runtime versions or install latest dependencies. Flag EOL versions, plan verified upgrades and rollback, and avoid private, deprecated or experimental APIs without justification.
- For Python, read [modern Python and PEP standards](references/python-standards.md). Apply the latest applicable **implemented** standards, not every proposal or future syntax. Verify version-specific behavior, typing specs, packaging and official release notes as needed.
- For implementation and review, apply [production quality](references/production-quality.md) proportionally. Preserve strict type safety, reproducible tests, structured safe logging, security, operational visibility and release compatibility. Treat these as part of the design, not optional cleanup.

## Type safety, testing, and logging gates

- Give public interfaces, domain models, persistent records and external boundaries precise types and explicit nullability. Use type-safe language idioms and existing schema validation. Verify untrusted runtime inputs separately from compile/static type checking; never use casts, `Any`, ignore directives, assertions or loose schemas merely to silence an actual mismatch.
- Prefer one authoritative contract and generated types when the project already supports them. Verify serialized values, error/result contracts and compatibility. Run the existing strict type checker and formatter/linter; do not weaken compiler or checker settings to pass.
- Write focused behavior tests and regressions; use real DB/API/worker integration tests for consequential invariants when possible. Cover expected failure, boundary and negative authorization cases. Make tests deterministic; do not replace real behavior with mocks just to obtain green tests. Report actual checks and unrun tests.
- Use the established logger and structured fields at meaningful operation boundaries; log actionable outcomes/failures once, with safe correlation identifiers and appropriate severity. Redact sensitive data, preserve exception context, avoid logging every function or loop, and avoid print/debug statements in deployed application paths. Include appropriate metrics/trace correlation when operations need it, using existing infrastructure.

## Core engineering rules

- **KISS:** prefer direct control flow, guard clauses, standard constructs, straightforward data flow, and shallow nesting. Optimize for the reader who maintains the code next.
- **YAGNI:** solve today's requirements and known constraints; don't build hypothetical extension points, feature flags, provider layers, configuration, caching, or distributed services without a current reason.
- **DRY:** keep each invariant or business rule in one authoritative place. Extract meaningful repeated knowledge, not coincidentally similar syntax. Prefer local duplication over a premature or misleading shared abstraction.
- **SOLID:** give each cohesive unit one reason to change (S); introduce extension points only when genuine variation exists (O); preserve substitutable contracts (L); use small consumer-driven interfaces (I); isolate unstable dependencies where it improves testing or decoupling (D). Do not create a class/interface/factory merely to satisfy an acronym.
- **Separation of concerns:** isolate pure decisions from I/O and side effects where useful. Keep validation and authorization at trust boundaries, domain invariants in domain logic and database constraints where appropriate, and presentation separate from business rules.
- **Explicit over magical:** prefer types, meaningful names, predictable errors, and explicit inputs/outputs over implicit state, reflection, metaprogramming, and opaque abstractions.

## Minimal code and naming

- Use idiomatic built-ins, collections, iterators, standard libraries, framework features, and existing vetted utilities before implementing equivalents.
- Prefer clear expressions, early returns, sensible defaults, simple comprehensions or collection pipelines, and direct return values. Avoid overly dense one-liners, chained ternaries, hidden side effects, clever bit tricks, repeated traversals, and needless conversions.
- Use meaningful, short domain names. Name variables for what they represent, functions for what they do (e.g. `find_user`, `ensure_access`), booleans as predicates (`is_active`, `has_permission`), and classes as meaningful nouns. Match language conventions.
- Distinguish singular/plural, IDs from objects, units, nullability, and domain concepts (e.g. `timeout_ms`, `tenant_id`, `pending_orders`). Avoid arbitrary abbreviations, generic suffixes (Manager/Helper/Util/Service without a real role), misleading synonyms, or redundant namespace prefixes. Use short conventional names only in small obvious scopes.
- Avoid fixed line-count targets. Split by responsibility, comprehension, and testing value, not arbitrary function lengths. Keep formatter-standard whitespace, type annotations when useful, and meaningful names even when longer.

## Conditional complexity and branch reduction

For new or refactored branch-heavy code, read [conditional refactoring (CF 0000)](references/conditional-refactoring.md). Identify the kind of decision before choosing a construct; compare behavior and total complexity rather than raw line count.

- Prefer guards for failures, dictionaries for value/alias selection, sets for membership, pure predicates for reusable policy, typed allowlisted schema updates for simple repeated fields, and explicit transition tables for state-dependent workflows. Use function dispatch, structural matching, or Strategy only when simpler forms do not express real variation.
- Consolidate duplicate invariants at the owning boundary, hoist genuinely shared checks, remove proven unreachable branches, compute repeated values once, and retain explicit side effects and concise meaningful names. Do not hide complexity in helpers, lambdas, decorators, generic rule engines, reflection or nested ternaries.
- Preserve absent/null/falsy distinctions, ordered validation, exact meaningful error contracts, tenant/object authorization, state invariants, transaction and lock order, idempotency, audit and effect sequencing. Never mass-assign sensitive ORM fields or merge different access policies simply because their syntax resembles each other.
- For review/cleanup, measure branch hotspots and nesting from actual code when useful; show targeted before/after examples and the relevant CF patterns. Prove equivalence with table-driven tests, truth tables and relevant integration tests. Report deliberate bug fixes separately and avoid fixed LOC or branch-removal quotas.

## Functions, classes, and composition

- Default to a plain function for stateless transformations, predicates, validation, and independent operations. Prefer pure functions, explicit parameters, narrow return types (reuse existing schemas instead of untyped dictionaries at public boundaries), and no unexpected input mutation.
- Extract a function when it names a meaningful step, isolates a rule, enables testing, or removes real repetition. Do not extract trivial one-use wrappers that merely rename another call.
- Group cohesive behavior with its state in a class when lifecycle, invariants, resource ownership, or polymorphism warrants it. Prefer records/data classes for structured data and modules for related stateless functions.
- Prefer composition and dependency injection at meaningful boundaries over inheritance and global mutable singletons. Use inheritance only for a genuine substitutable relationship; interfaces/protocols only for a useful contract or variation.
- Avoid classes containing only static helpers, excessive getters/setters, generic base repositories, service locators, and layers that only forward the same arguments. Use design patterns to solve real problems rather than as templates.
- Use async for actual concurrent I/O; do not add async to synchronous CPU logic without a reason. Make side effects, cancellation, cleanup, and ownership clear.

## Comments, docstrings, and documentation

- Make the code explain **what** using names, types, structure, and tests. Comment **why**: nonobvious business constraints, invariants, concurrency ordering, security assumptions, algorithms, compatibility workarounds, and trade-offs.
- Document public APIs and nonobvious functions/classes in the repository's style. Describe purpose and only relevant arguments, return semantics, side effects, units, exceptions, preconditions, concurrency or complexity. Do not duplicate obvious signatures or type annotations.
- Keep docstrings concise; use examples only when they clarify an ambiguous contract. Do not add boilerplate docstrings to every trivial helper unless required by project policy.
- Remove stale, redundant, narrating comments, commented-out code, placeholder TODOs, decorative headers, and generated text. Retain necessary legal notes, tooling directives, and external contract documentation. Update affected docs alongside behavior.
- Write precise, plain language; avoid claims like robust, enterprise-grade, seamless, or optimized without specific evidence.

## DSA and scalability gates

- Select structures and algorithms from actual operations and constraints; reason about worst-case, average/amortized time, memory, and input distributions when relevant. Prefer direct scans at small scale, appropriate sets/maps/indexes for lookups, bounded/streamed processing for large input, and sorting only when needed.
- Check for avoidable nested loops, repeated scans/sorts, unbounded queues, recursive depth, excessive copies, N+1 queries, inefficient serialization, and unbounded concurrency. Do not trade correctness, ordering, or memory guarantees for a superficial Big-O improvement.
- Start with the simplest modular deployable design. Add indexes, batching, pagination, caching, queues, distributed workers, or service boundaries only when required by workload, isolation, reliability, or measured bottlenecks. Explain the cost and operational failure modes.
- Keep resources bounded; use explicit timeouts, appropriate retry policy, transactions, idempotency, and backpressure when relevant. Preserve tenant and authorization boundaries. Avoid speculative microservices or distributed coordination.
- Optimize algorithm, I/O, data model, and expensive external calls before micro-optimizing language syntax; measure before and after comparable workloads.

## Quality gate (apply proportionally)

- Verify expected behavior, empty/null inputs, boundary values, duplicates, invalid states, authorization, errors, resource cleanup, and compatibility as applicable.
- Trace feature wiring across real UI/API/worker/database dependencies where applicable. A file, mock, successful compile, or passing isolated unit test alone does not prove end-to-end behavior.
- Test contracts and invariants, not implementation details. Include regressions, failure paths, concurrency or isolation tests when risk warrants. Never remove or weaken meaningful tests just to make a change pass.
- Avoid silent exceptions, swallowed errors, fake success, hardcoded secrets, injection-prone queries, unbounded retries, accidental mutation, race conditions and non-atomic invariants.
- Check that new dependencies, configuration, files, abstractions, and public APIs earn their cost. Follow local formatting, lint, accessibility, and typing rules.
- For a tricky trade-off or review use [engineering decisions](references/engineering-decisions.md); for concrete simplification patterns use [examples](references/examples.md).

Stop when the complete requested behavior and relevant quality gates are met; if blocked, state what remains instead of claiming done. Do not chase marginal line savings or unrelated refactors.
