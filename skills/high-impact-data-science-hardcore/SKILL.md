---
name: high-impact-data-science-hardcore
description: Decision-grade analysis where being wrong is expensive — causal inference vs correlation, experiment design with power/MDE and sequential-testing discipline, survival and time-series pitfalls, SQL correctness, uncertainty communication, Simpson's paradox, and base rates. Use when a causal claim, an experiment readout, or a high-stakes number must survive scrutiny. Scope vs high-impact-data-science: that skill covers routine analysis, modelling, and stats; this one covers causal identification, experiment validity, and adversarial checking of conclusions. Not for ML training pipelines, use high-impact-ml-coding; not for routine dashboards or exploratory analysis, use high-impact-data-science; not for funnel maths, use high-impact-marketing-hardcore.
---

# High-Impact Data Science Hardcore

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md). Routine analysis/modelling/dashboards belong to high-impact-data-science.

## First decision

Classify the claim before touching data: descriptive (what happened), predictive (what will happen), or causal (what happens if we intervene). Each needs different evidence. Most expensive errors are descriptive or predictive results presented as causal. If the decision needs a causal answer and the data cannot identify one, say so and design the experiment or quasi-experiment that could — do not upgrade correlation with confident language.

## Working rules

1. **Correlation is not an effect.** Before claiming X caused Y, name the confounders: variables that plausibly drive both. Sketch the causal structure in words (a DAG described plainly: what affects what, what is a collider you must not condition on, what is a mediator you must not control away).
2. **Quasi-experiments carry assumptions — state them.** Diff-in-diff needs parallel trends; regression discontinuity needs no manipulation at the cutoff and only speaks near it; instrumental variables need an instrument that moves treatment and affects the outcome only through it. Name the assumption, test what is testable (pre-trends, balance, placebo cutoffs), and report how conclusions change if it fails.
3. **Design experiments before running them.** State hypothesis, primary metric, randomisation unit, and guardrail metrics up front. Compute power and minimum detectable effect from real baseline variance and traffic; if the MDE is larger than any plausible effect, the experiment cannot answer the question — say so before spending the traffic.
4. **No peeking without a sequential plan.** Checking significance repeatedly and stopping when it looks good inflates false positives far beyond the stated level. Either fix the sample size and wait, or use a proper sequential method with adjusted thresholds. Report which regime was used; a peeked p-value is not a p-value.
5. **Survival and time-series pitfalls.** Censoring is information, not missing data: users who have not churned yet are not "retained forever". Watch leakage from future windows, seasonality and trend masquerading as effects, non-stationarity breaking yesterday's model, and autocorrelation making naive intervals far too narrow. Split time-ordered data by time, never at random.
6. **SQL correctness is analysis correctness.** Join fan-out silently multiplies rows and sums; check row counts and key uniqueness before and after every join. Handle NULLs explicitly (they vanish from comparisons and aggregates in ways that bias results), pin timezones and date boundaries in writing, and deduplicate on a stated key with a stated tie-break. Reconcile totals against a trusted source before interpreting anything.
7. **Communicate uncertainty, not just points.** Every headline number ships with an interval and what the interval does not cover (sampling error only, or also measurement and assumption error). Run sensitivity checks: alternate definitions, windows, exclusions. If the decision flips under a plausible alternative, that fragility is the finding.
8. **Check Simpson's paradox and base rates.** An effect that reverses within every subgroup, or appears only in aggregate, signals confounding by group mix — report both views and explain which answers the decision. Anchor on base rates before updating: a test or signal applied to a rare outcome produces mostly false alarms, however accurate it sounds.
9. **Pre-commit, then report all of it.** Write the analysis plan (metrics, subgroups, exclusions) before seeing outcomes where feasible. Report null and negative results, every metric checked, and every deviation from plan. Selective reporting converts analysis into advocacy.
10. **No invented precision.** Never quote effect sizes, intervals, or power numbers not computed from the actual data and design. Illustrative numbers are labelled illustrative, every time.

## Gates — stop and get explicit approval

- Running an experiment that withholds, degrades, or changes pricing, access, or treatment for real users.
- Presenting a causal claim externally, or using it for a costly or irreversible decision, before assumptions and sensitivity are shown.
- Analysing personal or sensitive attributes, or linking datasets in ways that could re-identify people.

## Verification / proof

- Reproduce headline numbers from raw data with an independent query path; totals reconcile to a trusted source.
- Assumption checks shown: pre-trends/balance/placebos for quasi- experiments, randomisation and sample-ratio checks for experiments.
- Sensitivity table: how the conclusion moves under alternate definitions, windows, and exclusions.
- A sceptic pass: the strongest alternative explanation, stated fairly, and what evidence rules it in or out.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-data-science | Routine analysis, modelling, or dashboard work |
| high-impact-ml-coding | The deliverable is a trained model in production |
| high-impact-marketing-hardcore | Funnel, CAC/LTV, or channel maths is the question |
| high-impact-grilling | The decision premise itself needs interrogating first |
| high-impact-backend-scaling | Instrumentation or event volume limits the data |

## Worked example (hypothetical)

Input: "Users who got the onboarding email activate more, so email causes activation; scale it." Decision: claim is causal but assignment was self-selected — motivated users opened mail; check balance and pre-trends, then run a randomised holdout sized from baseline variance before scaling, reporting the interval, not a point. Bad: compare openers with non-openers and quote the gap. Output shape: claim type, headline with interval, design and assumptions, data checks, sensitivity, rival explanation, decision.

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md). Official first: American Statistical Association, "Statement on Statistical Significance and P-Values" (Wasserstein & Lazar, 2016) — what a p-value does and does not license in a decision. Books: Ron Kohavi, Diane Tang & Ya Xu, *Trustworthy Online Controlled Experiments* (2020) — experiment design, guardrails, sample-ratio and trust checks at production scale; Joshua D. Angrist & Jörn-Steffen Pischke, *Mostly Harmless Econometrics* (2009) — identification assumptions for diff-in-diff, IV and regression discontinuity; Scott Cunningham, *Causal Inference: The Mixtape* (2021) — practitioner implementation of those quasi-experiments; Judea Pearl & Dana Mackenzie, *The Book of Why* (2018) — causal graphs, confounders, colliders and mediators. Papers: Ramesh Johari et al., "Peeking at A/B Tests: Why it matters, and what to do about it" (KDD, 2017) — why continuous monitoring breaks fixed-horizon p-values and what always-valid inference changes; E. H. Simpson, "The Interpretation of Interaction in Contingency Tables" (*Journal of the Royal Statistical Society*, 1951) — aggregate-versus-subgroup reversal behind Simpson's paradox checks.

## Output format

```text
Claim type: descriptive / predictive / causal — and the decision it feeds
Answer: headline number with interval, in one line
Design: experiment or identification strategy, assumptions stated
Data: source, grain, joins/dedup/timezone checks, reconciliation
Checks: balance / pre-trends / placebos / sample-ratio, as applicable
Sensitivity: alternate definitions and windows, conclusion stability
Alternative explanation: strongest rival story, evidence for/against
Not run: untestable assumptions, unmeasured confounders, power limits
Decision: act / wait / run the experiment that would settle it
```
