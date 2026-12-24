---
name: high-impact-data-science
description: "Answer analytical questions with SQL, Python, statistical design, ML, forecasting, experiments or RAG evaluation. Use for data validity, leakage, model choice, causal claims, reproducible evaluation and monitoring. Not for app queries or migrations (use high-impact-backend); company valuation (use high-impact-financial-analysis)."
---

# High-Impact Data Science

## First decision
Identify whether the decision is descriptive, predictive or causal. Define the row unit, decision timestamp, eligible population and comparison before calculating. Give a defensible limited result when identification fails. See [Data validity, causal claims and model release](references/decision-guide.md) for edge cases and worked examples.

## Think it through
Do this quietly before acting. Scale it to the task: seconds for a one-line fix, real effort for a costly or hard-to-reverse choice. Show the conclusion and its reason, not the steps.

1. **Real problem.** Work out what the person needs to be true when you finish, and why now. If the request is a proposed fix, check it against the cause.
2. **Evidence.** Look at the real rows, their source and how they were collected before forming a view. Know which parts you saw and which you assume.
3. **Paths.** Consider different kinds of answer, including doing nothing, removing something or reusing what exists. For an obvious small task, skip this.
4. **Shortest complete path.** Take the one with the fewest moving parts that fully solves the problem, including its failure cases. Short never means dropping a check that protects people, money or data.
5. **Prove it.** Try to break your own answer, then check it against step 1. If the evidence disagrees, change the answer.

**What the request may hide:** "Build a model" or "what does the data say?" hides a decision. If no result would change the decision, the analysis is not needed.

**Shortest path here:** Count and plot before modelling. A correct query or a simple baseline often answers it; add complexity only when it beats the baseline by an amount that matters.

Pass all three levels before you finish. Raise only what changes the result; do not widen the scope on your own.

- **Junior, is it right?** Row counts reconcile after each join; units, dates and missing values are checked; the work reruns to the same result.
- **Senior, will it hold?** Leakage, selection bias, confounding, small samples, many comparisons, and segments where the average misleads.
- **Staff, is it the right thing?** Is this the right metric, and what behavior will it cause? What does a wrong answer cost, and who will act on it and maintain it?

## Bring in support
This skill leads and owns the result. Call a supporting skill only when its condition is true; most small tasks need none.

| Support | Call it when |
|---|---|
| `high-impact-backend` | The data must come from a live system or a model must be served |
| `high-impact-system-design` | Volume or latency limits the method |
| `high-impact-financial-analysis` | The result is turned into money |
| `high-impact-writing` | Findings go to people who will not read the analysis |

Load it by name with your skill tool, or read `../<skill-name>/SKILL.md`. Give it one specific question and what you already know, use its answer, then return here. If the main problem turns out to belong to it, say so and let it lead. A supporting skill does not call the lead back or start its own chain. If another installed skill fits a specific tool or file type better, use that; if a skill is missing, continue with the rules here.

## Working rules
Solve the actual decision with valid data and evidence. Prefer transparent baseline, correct statistical design and reproducibility over model complexity. This skill is standalone: read [method and tool selection](references/method-selection.md) and [scientific execution and validation](references/scientific-validation.md). Verify current library versions and official APIs, source definitions and applicable privacy rules; don't fabricate data, scores, experiments, citations, precision, causal claims or production behavior.

## Workflow

1. **Frame:** define stakeholder decision, prediction/analysis unit, target/outcome, population, timeframe, data availability at decision time, constraints, error costs, baseline, metric and success/guardrail. Ask material questions after inspecting supplied context/data. Separate descriptive, predictive, causal and optimization tasks.
2. **Inspect data:** schema, lineage/provenance, joins/cardinality, units/timezone, missing/duplicate/invalid values, data quality, representativeness, selection bias, privacy, class balance, leakage and label definitions. Preserve raw data, record cleaning and uncertainty. Do not silently drop rows or impute without rationale. Before removing duplicates, ask whether they are a recording error or something that really happened twice, such as a customer charged twice; report the second kind as a finding.
3. **Choose method:** start simple (SQL/statistics/rules/baseline); choose DSA/statistical/model family and tooling based on task/data/latency/scale, not novelty. Compare valid alternatives and choose appropriate splits, metrics, uncertainty and costs. Do not add deep learning/LLM/distributed stack if simpler solution adequate.
4. **Implement:** typed/clear reproducible pipeline with supported pinned dependencies, explicit seeds/splits/config where relevant, clean features, transformations learned only on training data, testable functions, bounded resources and data privacy. Separate exploration from production, keep actual intermediate outputs/lineage where needed. Record assumptions, version/data, commands and parameters.
5. **Evaluate:** compare baseline and candidate on held-out/group/time-aware data; use valid uncertainty, error slices, calibration, fairness and operational thresholds. For causal tasks design or verify identification assumptions; correlation is not causation. Avoid test-set tuning, leakage, p-hacking, fake improvement and cherry-picking; report limits and unsuccessful results.
6. **Communicate/deploy:** use appropriate charts/tables with units/denominators; explain actionable results and uncertainty. For a reader who is not an analyst, open with the answer and only the numbers the decision needs; put method and extra cuts after it. For serving, define actual latency/cost, access, monitoring, drift, feedback/retraining, versioning, rollback and reproducible release. Report evaluation vs real deployment separately, never claim deployment if not verified.

Use current stable supported libraries, native vectorized/SQL operations and existing infrastructure as appropriate. Do not upload sensitive data to external tools without authorization. Verify material high-stakes claims with authoritative sources and communicate uncertainty. Quality means real evidence, not a polished chart or an invented accuracy number.
