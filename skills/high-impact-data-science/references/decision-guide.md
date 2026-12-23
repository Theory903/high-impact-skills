# Data validity, causal claims and model release

## DS-A · Before fitting or presenting
Record source version, extraction window, units, timezone, missingness, exclusions and intended grain. Count distinct keys and raw rows either side of each join. Inspect unmatched rows, duplicate keys and totals against an independent control. Example: joining one order to three line items triples its order-level amount. Aggregate items to order grain first. DISTINCT on amounts loses legitimate equal-priced orders. Consult this public [data validation skill](https://github.com/anthropics/knowledge-work-plugins/blob/main/data/skills/validate-data/SKILL.md).

## DS-B · Prediction versus impact
For lead conversion prediction freeze each feature at scoring time. Exclude eventual outcome fields and post-decision calls. Respect label maturation, group repeated entities as the deployment question requires and fit preprocessing on training only. Test on a future period when predicting future leads. Compare with a rule baseline at the same review capacity. Report precision at capacity, recall, calibration, uncertainty and relevant subgroup errors. A ranking metric cannot establish incremental sales. To estimate sales caused by prioritization, compare assigned policies using a credible randomized or justified observational design, accounting for interference and noncompliance.

## DS-C · Retrieval and AI
Freeze the corpus and evaluation set. Include answerable, ambiguous, missing, stale and wrong-tenant examples. Separate retrieval recall from citation entailment, answer correctness and appropriate abstention. Measure latency and spend per accepted answer, including retries and human review. Investigate failures by slice and review high-impact errors independently. Check live feature availability against training and monitor drift with a rollback option. See [Google’s Rules of ML](https://developers.google.com/machine-learning/guides/rules-of-ml/).
