# Feature business thinking — from idea to company decision

| Lens | Questions to answer | Evidence / deliverable |
|---|---|---|
| Customer / UX | Who has job, how often and painful? What is workaround? Is it understandable and accessible? | research, tasks, journey, prototype/usability; unvalidated assumptions labeled |
| Market / strategy | Segment/ICP, competition including no-buy, fit with current product, differentiation, timing | market/source dates, sales evidence, positioning, non-goals |
| Product | Outcome, activation, adoption, retention, success metric/guardrails, MVP | opportunity tree, testable outcomes, alternatives |
| Commercial | Paying customer, pricing/packaging, incremental deal/expansion, willingness to pay, GTM | pipeline evidence not guaranteed sales, unit economics |
| Finance | net incremental revenue/retention, capex/opex, gross contribution, cash, opportunity cost | driver model, scenarios and assumptions |
| BA | AS-IS/TO-BE, roles, data, state, rules, exception, acceptance | requirement and workflow matrix |
| Engineering | existing capabilities, contracts, integration, data isolation, DSA, scale, maintainability | estimate range after real dependency review, no made-up commitments |
| Data/AI | data availability, rights/quality, baseline, error cost, evaluation, human review, latency/cost | real dataset or labeled hypothesis; no fictional accuracy |
| Operations | owner, support, workflow handoff, manual QA, reconciliation, service load | capacity, cost-to-serve, SLO and failure recovery |
| Risk/compliance | privacy/security/access, consumer harms, regulatory/contract, audit, vendor | specific risk/control/owner, verified applicable law |
| Delivery | dependency, team capacity, phased validation, launch/rollback, sales training | pilot/acceptance and decision gates |
| Lifecycle | adoption, contribution, reliability, improvement/retirement, migration | feedback cohorts and kill/sunset criteria |

## Incremental business case

Use only supplied/verified inputs or explicitly labeled examples/scenarios. Incremental net revenue = attributable new/expansion revenue + defensible retained revenue − cannibalization/discounts/refunds (avoid double counting). Incremental contribution = net incremental revenue − variable COGS, inference/API/compute/storage/service/fulfillment/support and other truly incremental costs + validated incremental cost savings (don't count avoided cost twice). Cash model includes one-time development, onboarding/migration, ongoing labor/ops/vendor, working capital/collection, required capex/tax as appropriate, timing and funding. Incremental cash flows discounted with appropriate assumptions for NPV when meaningful. Development capacity has opportunity cost even if salary already budgeted; distinguish allocation vs avoidable cash. Break-even positive contribution per unit = relevant fixed incremental cost / unit contribution; use time-varying scenario if needed. Show downside/base/upside and sensitivity to adoption, pricing, error, cost, retention, rollout delay, service volume, customer concentration. Explain unknown data and actual validation plan; never promise ROI.

Illustrative SaaS feature archetypes (not claims about a real project):
- Competitive-intelligence crawler: customer decision frequency, permitted public-data coverage/provenance/freshness, cost per refresh including AI/API/compute, false/missing SKU matching, retry/queue capacity, pricing and retention, legal/platform limits.
- CRM sales automation: actual time saved and conversion lift with control/holdout, consent and qualification, audit trail, false success, duplicate messaging and support cost.
- Geospatial overlays: source licensing/accuracy, useful planning decision vs map visual novelty, tile/storage/query costs, provenance, scale and safety.
- AI hiring/intake scoring: validate job relevance/data labels, bias/error and human decision/override, privacy, authorization, audit and compliance; no automatic rejection or performance claim from mock.
- Fintech onboarding: verified KYC/integration obligations, consent/data minimization, failure recovery, provider costs, manual review, security and regulator review before real use.

## Feature decision memo / pitch

1. Decision and specific ask (pilot/build/hold/reject/retire; owner).
2. Problem and verified customer evidence, segment, current alternative and opportunity cost.
3. Options and comparative evaluation; why smallest coherent scope, what not to build.
4. Value proposition and actual behavior, UX/requirements, pricing/enablement and KPIs.
5. Driver-based economics (assumptions/base/downside/upside/cash) and capacity.
6. Feasibility, security/privacy, operations, failure paths and risk mitigation.
7. Pilot design, acceptance/guardrails, timeline range/dependencies, rollout/rollback and stop conditions.
8. Unresolved decisions and named owners, forecast vs commitment.

Do not add a feature simply because similar product uses it, a demo exists, or an AI can build it quickly. Verify product-market fit and repeatable value; consider no-code/process improvement, buying and partnership before building.

## Evidence ladder and reusable pilot economics
Use interviews/requests for hypotheses, observed task behavior for problem evidence, paid commitments for willingness to pay and renewal/cohort outcomes for durable value. None guarantees the next level. Record experiment ID, segment, hypothesis, approach/sample, evidence quality, time/cost cap, proposed pass/fail/stop thresholds, outcome, owner and decision; thresholds derived from business constraints, not universal benchmarks.

Monthly paid-account model: closing accounts = opening + new − churned; use period-average active users for usage cost, contracted pricing and stated billing/recognition assumptions for revenue. Variable cost per account = refreshes × cost per refresh (requests/retries/inference/compute/storage/review) + variable support/vendor costs. Contribution = incremental revenue − attributable variable costs; separately subtract incremental fixed expenses and one-time cash/investment. Define gross margin by applicable cost policy, not interchangeably with contribution. Calculate break-even adoption only if per-account contribution is positive, and runway using cash flow including collection timing. Model downside/base/upside with sensitivity to refresh intensity, churn, price, error/review frequency and cost.

Competitor information pilot: verify source permissions, terms and robots policies (not authorization by themselves), lawful data collection, source URL and timestamp, citation/provenance, freshness, coverage, missing-data behavior, content manipulation/prompt injection defense, false SKU matches, tenant isolation, access revocation and quality thresholds by segment; escalate uncertain output for human review and suppress unsupported claims.
