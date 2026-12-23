# Scientific execution and validation gates

## Data quality and lineage

| Dimension | Check |
|---|---|
| Identity/cardinality | Primary/foreign keys, duplicates, joins can multiply rows, grain aligned |
| Completeness | Missing by segment/time/target, unknown vs zero, label availability |
| Validity | Types/ranges/units, timezone/calendar, currency, outliers, stale values |
| Representativeness | Sampling frame, demographic/segment differences when relevant, selection and survivorship bias |
| Temporal leakage | No future events/features, as-of joins, label delay, time/group split, no post-treatment leakage |
| Pipeline leakage | Fit transforms/imputation/scaling/feature selection only on train within CV |
| Privacy | Consent/use permissions, minimal fields, sensitive attributes/access, no unnecessary external sharing |
| Provenance | Raw source, timestamp/version/hash as appropriate, transformation log, definition and owner |

Use train/validation/test chosen by scenario: random stratified for appropriate independent samples, group split when related entities, time-based rolling/backtest for temporal prediction. Hold out final test and avoid selecting by it. Establish trivial baseline; use CV only appropriate dependence structure. Don't report metrics on train alone. Report denominator, confidence/uncertainty and dataset limitations.

## Statistical thinking

Define estimand, population, unit, null/alternative if relevant, assumptions, effect sizes, intervals, missingness, multiple comparisons, power/duration where justified. Use observational analysis for association; causal identification via randomized or defensible designs, assess confounding/interference/selection and sensitivity. Avoid post-hoc metric switching or peeking until significant. Do not confuse statistical significance with business importance or lack of significance with equivalence. State error and decision costs. In experiments report assignment, exposure, sample size, guardrails and potential imbalance.

## ML evaluation checklist

Baseline versus model on same split/workload; metric rationale and threshold; data/feature definitions and availability; error/confusion analysis (slices, examples, tail); calibration and confidence when probabilities used; disaggregated fairness checks when relevant and lawful; robustness to missing/drift/out-of-distribution; latency, memory, serving cost; reproducibility, data/model version and config; human escalation/fallback for consequential predictions. Distinguish offline estimates from online outcomes.

For LLM/RAG, measure task success, groundedness/evidence/abstention, retrieval relevance, structured output validity, safe failure, adversarial inputs, privacy and token/latency/cost. Avoid circular judge claims and contaminated benchmark; evaluate with humans/verified labels when material. Do not ship agent/automation that overrides access or acts without appropriate approval.

## Deliverable and visualization

Report question, source/scope and as-of, methods/assumptions, data quality and limitations, actual findings (units/denominators/uncertainty), evaluation baseline, actionable interpretation and next step. Charts select bar for comparisons, line for time series, histogram/box for distributions, scatter for association, confusion matrix for classifiers; show relevant axis/units, meaningful baselines/scales, uncertainty when meaningful, accessible colors and labels. Do not imply causality with visual trend.

## MLOps

Version model, data/feature schema, code, dependencies and evaluation; use reproducible pipeline, resource bounds, access control, monitoring (data/model drift, error slices, latency/cost), feedback and label delay. Retraining trigger must be justified with held-out re-evaluation and rollout/rollback, not blind schedule. Canary/shadow when risk warrants. Test data contract, feature consistency, inference, failure, privacy and rollback. Report what was run locally vs validated in prod; no invented numbers or readiness claims.
