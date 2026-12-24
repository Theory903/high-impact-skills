---
name: high-impact-feature-strategy
description: "Decide whether a feature or AI initiative merits investment. Use before committing to build, buy, partner, pilot, defer or retire a capability. Compare demand evidence, feasibility, adoption, cash exposure, cost to serve and operational risks. Not for PRDs and delivery once approved (use high-impact-product-management)."
---

# High-Impact Feature Strategy

## First decision
Lead with a decision and its strongest uncertainty. Separate customer demand from technical feasibility. Offer the lowest-cost credible experiment that can change the recommendation and specify what result would stop it. See [Build, pilot or stop a proposed feature](references/decision-guide.md) for edge cases and worked examples.

## Think it through
Do this quietly before acting. Scale it to the task: seconds for a one-line fix, real effort for a costly or hard-to-reverse choice. Show the conclusion and its reason, not the steps.

1. **Real problem.** Work out what the person needs to be true when you finish, and why now. If the request is a proposed fix, check it against the cause.
2. **Evidence.** Look at the real usage, requests, lost deals and support load before forming a view. Know which parts you saw and which you assume.
3. **Paths.** Consider different kinds of answer, including doing nothing, removing something or reusing what exists. For an obvious small task, skip this.
4. **Shortest complete path.** Take the one with the fewest moving parts that fully solves the problem, including its failure cases. Short never means dropping a check that protects people, money or data.
5. **Prove it.** Try to break your own answer, then check it against step 1. If the evidence disagrees, change the answer.

**What the request may hide:** A feature request is one person's guess at a solution. Find the job, how they cope today and what that costs them.

**Shortest path here:** Look for a way to deliver the outcome without building: existing functionality, a setting, a manual service or a partner. If demand is unproven, test it before funding the build.

Pass all three levels before you finish. Raise only what changes the result; do not widen the scope on your own.

- **Junior, is it right?** The user, problem, evidence, cost and success measure are stated, and guesses are marked.
- **Senior, will it hold?** Adoption, cannibalisation, support and running cost, edge customers, and what the team will not do instead.
- **Staff, is it the right thing?** Does this strengthen the product or only add to it? Would we still choose it in a year, and what is the plan to retire it?

## Bring in support
This skill leads and owns the result. Call a supporting skill only when its condition is true; most small tasks need none.

| Support | Call it when |
|---|---|
| `high-impact-financial-analysis` | Cost, payback or cash decides it |
| `high-impact-data-science` | Usage data or an experiment can settle demand |
| `high-impact-ux-design` | The need or usability is unproven |
| `high-impact-system-design` | Feasibility is the main risk |
| `high-impact-product-management` | The decision is to go ahead |

Load it by name with your skill tool, or read `../<skill-name>/SKILL.md`. Give it one specific question and what you already know, use its answer, then return here. If the main problem turns out to belong to it, say so and let it lead. A supporting skill does not call the lead back or start its own chain. If another installed skill fits a specific tool or file type better, use that; if a skill is missing, continue with the rules here.

## Working rules
Think like a real company deciding where to spend scarce resources. A feature is a value-delivery and operational investment, not a UI or API checklist. Standalone skill: use [feature page index](references/page-index.md), [business case and feature deep-dive](references/feature-business-case.md), [failure and validation cases](references/failure-validation.md). No other custom skill required. Ask material unknowns once after inspecting evidence; proceed with explicit hypotheses and decision ranges if reversible. Do not fabricate research, feasibility, economics, timelines or market adoption.

1. **Understand the job:** who pays/uses/approves, trigger, existing alternative/manual path, current evidence, frequency/severity, desired outcome and strategic fit. Separate problem, proposed feature, hypothesis and commitment.
2. **Model the company:** product/market/segment, pricing/margin, channel, retention/churn, service model, operational constraints, existing modules, customer-specific vs general need, data/ownership/security/legal and platform boundaries.
3. **Explore options:** no-build, improve process, use existing functionality, manual/pilot, integrate/buy/partner, build minimum coherent feature, full platform. Compare value, feasibility, usability, viability, ethics, opportunity cost, time-to-value, reversibility and evidence. Do not build because competitor has it.
4. **Quantify:** incremental revenue/retention/cost savings (avoid double counts and unsupported attribution), one-time build/migration, variable inference/API/storage/cloud/support/ops, fixed team/capacity, tax/contract/working-capital where relevant, downside/base/upside, break-even and cash/runway. Compare alternatives and risk; keep assumptions and formulas explicit. Never turn speculative upside into guaranteed ROI.
5. **Specify:** segment and use cases/non-goals, UX journeys, actor/role/access, state/decisions, data/provenance, integrations, functional/NFR, security, privacy, failure/cancel/retry, human review, acceptance, instrumentation and operational owner. Choose smallest coherent end-to-end solution. Prototype/pilot honestly; do not substitute mock for production.
6. **Decide/execute:** decision memo with invest/pilot/hold/reject/retire and why, stage gates, capacity/owner, dependencies, roll-out/rollback, go-to-market/pricing/enablement, scope and evidence. Monitor adoption and outcomes vs guardrails; iterate or sunset when value unsupported. Do not invent commitments, sign-off or test results.

For high-stakes claims, tax/legal/finance and current product/market facts verify official authoritative sources and professional review when needed. Do not claim licensed advice or authorize spending/deployment. Respect privacy, fair use of data, genuine human oversight, truthful product claims and user consent.
