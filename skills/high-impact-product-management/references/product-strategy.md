# Product strategy, discovery and prioritization

## Decisions and artifacts

| Decision | Useful approach | Evidence / caveat |
|---|---|---|
| Which problem? | JTBD, user interviews, funnel/support analysis, opportunity solution tree | Actual user evidence; anecdote is not prevalence |
| Who is customer? | Segmentation, ICP, personas, buyer/user distinction | Validate behavior and willingness, no invented profiles |
| Why now? | Market shifts, constraints, competitive alternatives, strategy | Verify current facts/sources, dates and geography |
| Market size | TAM/SAM/SOM bottom-up or top-down triangulation | Units, assumptions, penetration and ranges; not investment guarantee |
| Positioning | Value proposition, differentiators, alternatives, messaging test | Evidence of customer value; not competitor speculation |
| Product vision | Problem, users, desired outcome, durable direction | Not feature list |
| North Star / OKRs | Outcome metric + input metrics + guardrails | Baseline, denominator, owner, timeframe, instrument |
| Discovery | Double Diamond, continuous discovery, hypothesis experiments | Choose method for decision; avoid mandated rituals |
| MVP | Minimum coherent end-to-end value with essential safety | Not incomplete broken slices/workarounds |
| Opportunity sizing | Impact, frequency, confidence, affected segment, cost | Estimate uncertainty; don't fabricate ROI |
| Prioritization | RICE (reach×impact×confidence/effort), ICE, MoSCoW, value/effort, WSJF | Consistent scales/time units; compare only like options; dependencies/security override scores |
| Kano | Explore expected/basic vs performance/delighters | Requires actual customer evidence |
| Roadmap | Now/next/later or outcome-oriented, milestones with confidence | Roadmap is forecast not promise; avoid false dates |
| Experiment | Hypothesis, success and guardrail metric, sample/assignment/stop rule | Causal design or clearly observational; no peeking bias |
| Adoption/retention | Activation, cohorts, engagement, churn | Definitions and denominators; distinguish active usage from value |
| Unit economics | Acquisition cost, retention, gross margin, payback if data supports | Assumptions and cashflow definitions; no invented figures |
| Launch | Readiness, GTM, onboarding, enablement, instrumentation, rollback | Scope, owner, go/no-go, actual adoption |
| Trade-offs | ADR/decision memo, options, recommendation, risks | Explicit decision authority and reversal cost |

## PRD template

Problem/evidence; target users/jobs; objective/metrics and guardrails; scope/non-goals; current and desired workflow; requirements and acceptance criteria; roles/permissions; data/analytics; NFRs (privacy/security/accessibility/performance/reliability); dependencies/constraints; alternatives/rationale; rollout/rollback, validation, open questions and decision owner. Use unique IDs or existing tracking convention when needed. Do not force all headings for a small request.

Requirements specify outcomes and observable behavior, not arbitrary engineering architecture unless constraint actually agreed. Maintain traceability from opportunity → objective → requirement → acceptance/metric → release evidence. For ambiguous technical feasibility consult real owners/data rather than claiming promises.
