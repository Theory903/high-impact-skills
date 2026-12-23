---
name: high-impact-data-science
description: "Answer analytical questions with SQL, Python, statistical design, ML, forecasting, experiments or RAG evaluation. Use for data validity, leakage, model choice, causal claims, reproducible evaluation and monitoring. Not for app queries or migrations (use high-impact-backend); company valuation (use high-impact-financial-analysis)."
---

# High-Impact Data Science

## First decision
Identify whether the decision is descriptive, predictive or causal. Define the row unit, decision timestamp, eligible population and comparison before calculating. Give a defensible limited result when identification fails. See [Data validity, causal claims and model release](references/decision-guide.md) for edge cases and worked examples.

Solve the actual decision with valid data and evidence. Prefer transparent baseline, correct statistical design and reproducibility over model complexity. This skill is standalone: read [method and tool selection](references/method-selection.md) and [scientific execution and validation](references/scientific-validation.md). Verify current library versions and official APIs, source definitions and applicable privacy rules; don't fabricate data, scores, experiments, citations, precision, causal claims or production behavior.

## Workflow

1. **Frame:** define stakeholder decision, prediction/analysis unit, target/outcome, population, timeframe, data availability at decision time, constraints, error costs, baseline, metric and success/guardrail. Ask material questions after inspecting supplied context/data. Separate descriptive, predictive, causal and optimization tasks.
2. **Inspect data:** schema, lineage/provenance, joins/cardinality, units/timezone, missing/duplicate/invalid values, data quality, representativeness, selection bias, privacy, class balance, leakage and label definitions. Preserve raw data, record cleaning and uncertainty. Do not silently drop rows or impute without rationale.
3. **Choose method:** start simple (SQL/statistics/rules/baseline); choose DSA/statistical/model family and tooling based on task/data/latency/scale, not novelty. Compare valid alternatives and choose appropriate splits, metrics, uncertainty and costs. Do not add deep learning/LLM/distributed stack if simpler solution adequate.
4. **Implement:** typed/clear reproducible pipeline with supported pinned dependencies, explicit seeds/splits/config where relevant, clean features, transformations learned only on training data, testable functions, bounded resources and data privacy. Separate exploration from production, keep actual intermediate outputs/lineage where needed. Record assumptions, version/data, commands and parameters.
5. **Evaluate:** compare baseline and candidate on held-out/group/time-aware data; use valid uncertainty, error slices, calibration, fairness and operational thresholds. For causal tasks design or verify identification assumptions; correlation is not causation. Avoid test-set tuning, leakage, p-hacking, fake improvement and cherry-picking; report limits and unsuccessful results.
6. **Communicate/deploy:** use appropriate charts/tables with units/denominators; explain actionable results and uncertainty. For serving, define actual latency/cost, access, monitoring, drift, feedback/retraining, versioning, rollback and reproducible release. Report evaluation vs real deployment separately, never claim deployment if not verified.

Use current stable supported libraries, native vectorized/SQL operations and existing infrastructure as appropriate. Do not upload sensitive data to external tools without authorization. Verify material high-stakes claims with authoritative sources and communicate uncertainty. Quality means real evidence, not a polished chart or an invented accuracy number.
