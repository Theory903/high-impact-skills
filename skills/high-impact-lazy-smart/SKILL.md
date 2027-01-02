---
name: high-impact-lazy-smart
description: Lazy-smart engineering — spend effort once so it is never spent again: templates and components before one-off code, reusable modules with real interfaces, an MVP-to-production path with seams/config/migrations/observability scaled to stage so growth is addition not rewrite, boring technology, deleting code, automating repeated toil, and optimising only after correctness and profiling. Use when the same code/UI/workflow keeps being rebuilt, when an MVP must survive into production, or when choosing between clever and reusable. Not for framing a recurring document/deliverable, use high-impact-templates; not for algorithm/concurrency depth on a hot path, use high-impact-hardcore-coding; not for capacity under load, use high-impact-backend-scaling; not for removing existing duplication or restructuring code without behaviour change, use high-impact-codebase-refactor.
---

# High-Impact Lazy Smart

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md). Also [quality-floor](../../shared/quality-floor.md) · [git-workflow](../../shared/git-workflow.md). Lazy-smart = front-loaded thinking so work is done once, correctly, in a shape never redone; lazy-dumb (skipping the thinking, paying interest forever) is refused.

## First decision

Name what keeps being rebuilt or will be: the same form, table, auth flow, API client, report, deploy script, prompt, page layout. Count honestly — how many times has this been written, how many more times will it be? Reuse pays when repetition is real or near-certain. Building a framework for a thing used once is not lazy-smart; it is gold-plating wearing a productivity costume.

## The lazy-smart order of operations

Before writing anything new, walk this ladder and stop at the first rung that solves it:

1. **Delete.** Does this need to exist? The cheapest code is the code removed; the cheapest feature is the one killed by the KILL rule before it was built.
2. **Reuse as-is.** Existing component, module, template, or library already in the stack. Search before writing — codebase, then ecosystem, then the web via high-impact-reference.
3. **Configure.** Existing thing plus config/props/flags covers the new case. Config is cheaper than a fork.
4. **Extend at a seam.** Add the variation behind the existing interface so every caller benefits.
5. **Extract.** Second real use appears: pull the shared part into a component/module with a named interface. (Rule of three is a guide, not a law — extract at two when the seam is obvious and the copies are already drifting; wait for three when the shape is still changing.)
6. **Build new, reusable.** Only now write new code — and write it as the component the next three uses will need, not the hack this one use tolerates.
7. **Automate.** Anything done by hand three times becomes a script, template, checklist, or agent workflow — with gates where it touches money, publishing, or production.

## Templates and components before one-offs

- **Template the frame, componentise the parts.** Documents, pages, APIs, and workflows get a template (see high-impact-templates for anatomy); repeated UI/logic inside them becomes components with props/contracts, examples, and anti-examples.
- **Component contract:** name, purpose, inputs, outputs/events, states (loading/empty/error/success), accessibility, theming, deliberate non-goals. Missing error/empty states get reinvented per consumer.
- **Design for the second consumer.** Even with one caller today, keep business logic out of the reusable part, pass data in, emit events out, and avoid reaching into globals. The second consumer should be an import, not a refactor.
- **Catalogue what exists.** A searchable index of components/templates/utilities, updated in the same change that adds one — unfindable gets rebuilt.
- **Version and deprecate, never silently break.** Consumers cite versions; breaking changes get migration notes. A reusable thing nobody trusts gets forked, and forks are rework with extra steps.

## Reusable code, always

- **Interfaces over implementations.** Depend on contracts (types, schemas, protocols), so the inside can change without touching callers. The interface is the promise; keep it small, stable, and honest about errors.
- **Pure core, impure shell.** Business rules as pure functions over data; I/O, clocks, randomness, and network at the edges. Pure cores are testable, portable, and reusable in the next project without surgery.
- **Configuration over hardcoding.** Endpoints, limits, feature flags, copy, and thresholds live in config with sane defaults — the same build runs dev, staging, prod, and the next client.
- **Errors as values with names.** Typed, distinguishable failures callers can act on; no stringly-typed mystery errors that every consumer must re-parse.
- **Tests travel with the reusable part.** The component/module ships with its tests and examples, so reuse comes with proof, not hope.
- **No copy-paste with edits.** Duplicated code with small changes is the rework factory: every bug fix must be applied N times and will be missed in one. Parameterise the difference or extract the sameness.

## MVP to production without rewrite

An MVP is a scope decision, not a quality exemption. Build the smallest thing that proves value, on seams that let it grow by addition:

- **Seams from day one:** module boundaries, an API/contract between frontend and backend, a data-access layer, and an interface in front of every external service (payments, email, LLM, storage) so vendors can be swapped or faked in tests.
- **Data done right early:** real schema with constraints, migrations from the first table (never hand-edited production DDL), IDs and timestamps and soft-delete/audit fields where the domain will need them. Data shape is the hardest thing to retrofit; UI is the easiest.
- **Config and environments:** twelve-factor discipline scaled to stage — env-based config, no secrets in code, one-command local run, staging that resembles prod.
- **Auth and tenancy boundaries early** if they will ever exist: retrofitting multi-tenancy or permissions into a single-user MVP is a rewrite; a `user_id`/`tenant_id` column and a check at the boundary from day one is nearly free.
- **Observability scaled to stage:** structured logs with correlation IDs and one health endpoint at MVP; metrics, tracing, and alerting as users and money arrive. You cannot debug production you cannot see, and adding visibility during an incident is the most expensive time to add it.
- **Idempotency and retries** on anything that charges, sends, or writes externally — duplicate effects are production's favourite bug and cheapest to prevent at design time.
- **Feature flags** for risky or partial launches, so release and deploy are separate decisions and rollback is a switch.
- **The upgrade path is written down:** what triggers the next stage (users, revenue, load, compliance), what gets added at each trigger, and what is deliberately not built yet. MVP-to- prod is a staircase with named steps, not a cliff labelled "rewrite later."

Stage it: seams/schema now (cheap, hard to retrofit); scale/polish/platform later (expensive, easy to add).

## Best optimised code — in the right order

1. **Correct first.** Optimised wrong code is just faster wrong. Tests and invariants before speed.
2. **Readable always.** Clarity is team performance; cleverness needing a comment to survive review is a liability unless the hot path demands it.
3. **Profile, then optimise.** Measure where time/memory actually goes; optimise the bottleneck, not the guess. Most systems are bound by I/O, queries, and N+1s, not by loop micro-tuning.
4. **Algorithm before micro-optimisation.** The right data structure beats a tuned wrong one by orders of magnitude (depth: high-impact-hardcore-coding).
5. **Cache with invalidation designed** (depth: high-impact-graph-caching) — a cache without an invalidation story is a stale-data bug on a timer.
6. **Prove the gain.** Before/after numbers on representative load, recorded where the next person will find them. An optimisation without measurement is a rumour.

## Boring technology, deleting code, automating toil

- **Boring by default:** proven stack, managed services, the framework the team already knows. Spend novelty budget only where novelty is the product. Every exotic choice is a maintenance mortgage.
- **Delete aggressively:** dead code, unused flags, stale templates, zombie components. Deletion is the only refactor that reduces surface area. Git remembers; the codebase does not need to.
- **Automate toil, gate consequence:** deploys, formatting, changelog, reports, reminders, data sync — automate the repetitive and reversible; keep human approval on merge, publish, spend, and client contact.
- **Checklists for the rest:** what cannot be automated yet gets a checklist in the template, so quality does not depend on memory or mood.

## When laziness is false economy

Stop and do the work properly when:

- Skipping tests/seams/schema now guarantees a rewrite later — that is not lazy, that is deferred expensive.
- The shortcut touches money, permissions, personal data, or safety. Shortcuts there are incidents in waiting.
- "Temporary" has no owner and no expiry date. Temporary without a trigger to revisit is permanent with worse design.
- Reuse forces unlike things together: a shared component bent into five shapes with flags is worse than two honest components. Split when variations fight.
- Abstraction before the second use, based on imagined futures. Speculative generality is rework pre-paid for a future that may not arrive.

Name the trade-off: saved now, possible cost later, trigger for the proper fix — recorded where the next builder will see it.

## Gates — stop and get explicit approval

- Adopting a new framework/platform/library that becomes a long-term dependency, or replacing the stack.
- Breaking changes to shared components/interfaces with live consumers.
- Deleting code/data paths still reachable in production.
- Automations that merge, publish, spend, or contact clients without a human gate.

## Verification

- Reuse check done: searched codebase/catalogue before building; what was reused, extended, or deliberately not reused is named.
- Component/module ships with contract, states, tests, example, and catalogue entry.
- MVP seams present: boundaries, migrations, config, auth/tenancy hooks, logs/health, idempotency where effects duplicate.
- Optimisation claims carry before/after measurements on representative load; correctness tests still pass.
- Duplication count went down or stayed flat; no copy-paste forks introduced.
- False-economy check: shortcuts named with owner, expiry/trigger.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-templates | The recurring thing is a document/deliverable frame |
| high-impact-reference | Choosing the reusable pattern/library from current best practice |
| high-impact-hardcore-coding | Bottleneck is algorithmic/concurrency depth |
| high-impact-backend-scaling | Growth stage is capacity, pooling, queues |
| high-impact-system-design-hardcore | Seams/boundaries are architecture decisions |
| high-impact-user-memory | Reuse should follow the user's own style and past patterns |
| high-impact-pattern-recognition | Deciding what actually repeats enough to componentise |

## Worked example (hypothetical)

Input: third admin page needs the same table, filters, and export as the previous two. Decision: climb the reuse ladder — extract the existing table into a component with a named contract, states, tests, and catalogue entry, instead of copy-pasting a third variant that triples every future fix. Bad: clone the page and promise to unify later. Output shape: repetition count, ladder rung chosen and why, component contract, MVP-to-production seams, deleted or automated work, false-economy check, next consumer.

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md). No official standard governs this meta-skill: primary evidence is the counted repetition in the actual codebase/workflow plus pack evals; external sources are foundations. Official/practitioner first: The Twelve-Factor App (12factor.net) — config/process/deploy seams that let an MVP grow without rewrite; Google SRE material (sre.google), *Site Reliability Engineering* (2016), ch. “Eliminating Toil” — which manual work is worth automating. Books: Andrew Hunt & David Thomas, *The Pragmatic Programmer* (1999) — DRY as one authoritative representation, reuse/extraction calls; John Ousterhout, *A Philosophy of Software Design* (2018) — deep vs shallow modules, interface complexity; Martin Fowler, *Refactoring* (2nd ed., 2018) — behaviour-preserving extraction. Papers: Frederick P. Brooks Jr., “No Silver Bullet” (1986) — essential vs accidental complexity, whether abstraction removes difficulty. Practitioner: Dan McKinley, “Choose Boring Technology” (2015) — novelty budget, boring-by-default stack choice.

## Output format

```text
Repetition: what keeps being rebuilt, count, expected future uses
Ladder: delete / reuse / configure / extend / extract / build / automate — rung chosen + why
Component/template: contract, states, defaults, example, catalogue entry
MVP→prod seams: boundaries, schema/migrations, config, auth, observability, idempotency
Optimisation: bottleneck measured, change, before/after proof
Deleted/automated: code removed, toil automated, gates kept
False-economy check: shortcuts taken, owner, revisit trigger
Next: second consumer, upgrade trigger, review date
```
