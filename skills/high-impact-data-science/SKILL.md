---
name: high-impact-data-science
description: Routine analysis and reporting that answers a business question from data — SQL queries, KPI definitions, dashboards, cohort and funnel reporting, exploratory analysis, and simple baseline forecasts or models. Use for weekly metrics, dashboard builds, "what do the numbers say" questions, and descriptive reporting a team will act on. Not for causal claims, A/B test validity, power, or adversarial checking of high-stakes conclusions, use high-impact-data-science-hardcore; not for ML training pipelines, use high-impact-ml-coding; not for funnel economics and CAC/LTV at scale, use high-impact-marketing-hardcore.
---

# High-Impact Data Science

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · [kra-kpi-metrics](../../shared/kra-kpi-metrics.md) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md). Neighbours: [data-science-hardcore](../high-impact-data-science-hardcore/SKILL.md) owns causal identification and experiment validity; [marketing-hardcore](../high-impact-marketing-hardcore/SKILL.md) owns funnel economics.

## First decision

Name the decision the number feeds, who acts on it, and what result would change the action. If no result changes anything, the analysis is decoration — say so and stop. Then fix the basics before calculating: row unit (one row is one what?), eligible population, timeframe, timezone, and the exact metric definition in words a non-analyst can repeat. Most dashboard disputes are definition disputes wearing chart costumes.

## Working rules

### Frame before querying

- Separate descriptive (what happened), predictive (what is likely next), and causal (what happens if we intervene) questions. This skill answers the first two routinely; a causal question is handed to data-science-hardcore rather than answered with descriptive evidence and confident language.
- Write the metric definition, denominator, exclusions, and comparison period before building. "Active users" without a window and an action is not a metric.
- Prefer the shortest complete path: count and plot before modelling. A correct query or simple baseline often answers the question; add complexity only when it beats the baseline by an amount that matters to the decision.

### Inspect the data you actually have

- Check schema, lineage, and how rows were collected. Verify units, date boundaries, timezone handling, missing and duplicate values, and class balance where relevant.
- Reconcile row counts after each join and totals against a trusted source (billing, product counters, a known report) before interpreting anything. A number that cannot be reconciled cannot be reported.
- Before removing duplicates, ask whether they are a recording error or something that really happened twice, such as a customer charged twice. Report the second kind as a finding, not a cleaning step.
- Preserve raw data; record every cleaning choice, exclusion, and imputation with its rationale. Never silently drop rows.

### Query and model at the right weight

- Start simple: SQL aggregation, cohort tables, rules, or a transparent baseline (last period, moving average, linear trend). Compare any fancier method against that baseline on held-out or later data, and keep it only if the gain is decision-sized.
- For predictive work, define features available at decision time only; anything recorded after the outcome is leakage and inflates every score. Split time-ordered data by time, never at random.
- Use supported, pinned library versions and native SQL/vectorised operations where they suffice. Record seeds, splits, parameters, and data version so the work reruns to the same result.
- State uncertainty in plain terms: range, sample size, and what the range does not cover. No invented precision — illustrative numbers are labelled illustrative, every time.

### Dashboards people can trust

- Every chart carries its definition, denominator, timeframe, and last-updated time on its face. A dashboard whose numbers need a meeting to interpret has failed.
- Show the comparison that makes the number meaningful: previous period, target, or cohort — and keep definitions stable across periods, or version them visibly when they change.
- Segment where the average misleads (plan, channel, region, new versus returning) and say which segment drives the headline movement.
- Design for the decision cadence: a weekly operating dashboard answers "what changed and where", not every question anyone might ever ask. Extra cuts live one click away, not on the front page.

### Communicate for the reader

- Open with the answer and only the numbers the decision needs; method, extra cuts, and caveats follow. For non-analysts, translate units into consequences ("about 40 extra refunds a week", not just a rate).
- Report limits and unsuccessful results alongside findings. A null result reported honestly saves the next team a month.
- Never fabricate data, scores, citations, or production behaviour. If the data cannot answer the question, deliver the defensible limited result and name the data that would.

### Failure modes

- **Definition drift:** the metric quietly changes meaning between periods, and the trend is an artefact. Detect by re-deriving last period's number with today's definition.
- **Denominator games:** rates reported without the base, or bases switched mid-comparison to flatter the result.
- **Average that lies:** headline improves while every segment worsens, or the reverse, because mix shifted. Always check the segments behind a surprising move.
- **Leakage-flattered model:** features from after the outcome make offline scores meaningless in production.
- **Dashboard graveyard:** charts nobody owns, definitions nobody remembers, numbers nobody trusts. Every dashboard needs an owner and a review cadence (starting point: quarterly) or retirement.

## Worked example

Input: "Build a weekly dashboard of signups and activation for the team." Decision: descriptive reporting for a Monday operating review. Define signup (account created, excluding test domains), activation (first project created within 7 days), timezone pinned to the business timezone, cohorts by signup week so activation is not understated for recent weeks. Reconcile signup counts against the billing system's account count for two sample weeks before publishing. Bad output: a chart of daily signups and same-day activation rate, no definitions, recent days looking like a collapse that is really incomplete cohorts. Good output: cohort table with definitions on the dashboard, reconciled totals, segment split showing which channel drives the week's change, and the one action the numbers suggest.

## Gates

- Approval before: publishing numbers externally, changing a shared metric definition, or uploading sensitive data to external tools.
- No dashboard ships without reconciled totals and definitions on its face.
- Causal language ("X drove Y") is gated: either the design supports it via data-science-hardcore, or the wording stays descriptive.

## Verification

- Rerun from raw data to final number; confirm identical results and that row counts reconcile after each join.
- Spot-check a few records by hand from source to output.
- Confirm units, dates, denominators, and exclusions match the written definition, and that segments sum to the headline.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-data-science-hardcore | The claim turns causal, or an experiment readout must survive scrutiny |
| high-impact-marketing-hardcore | The dashboard becomes funnel economics, CAC/LTV, or spend decisions |
| high-impact-financial-analysis | The result is turned into money — unit economics or an investment case |
| high-impact-ml-coding | A baseline becomes a trained model needing pipelines and drift monitoring |
| high-impact-backend-scaling | Data volume or serving latency limits the method |

## Source map (verify live, cite in output)

Follow [source-of-truth](../../shared/source-of-truth.md). Official: NIST/SEMATECH *e-Handbook of Statistical Methods* (itl.nist.gov) — method choice, EDA and uncertainty; scikit-learn documentation, "Cross-validation: evaluating estimator performance" — leakage/overfitting decisions in evaluation design. Books: John W. Tukey, *Exploratory Data Analysis* (1977) — look at distributions/residuals before modelling; Hastie, Tibshirani & Friedman, *The Elements of Statistical Learning*, 2nd ed. (2009) — bias–variance/model assessment; Richard McElreath, *Statistical Rethinking*, 2nd ed. (2020) — DAGs, priors and causal adjustment. Paper: Wasserstein & Lazar, "The ASA Statement on p-Values," *The American Statistician* 2016 — effect size and full reporting over significance thresholds.

## Top 1% vs average

Average ships a chart of averages with no denominator, cherry-picked window, and "significant" as the conclusion. Top 1% pins definition, denominator, cohort and timezone, reconciles to source totals, shows segments and uncertainty, states what would flip the decision, and separates description from causal claims.

## Output format

Answer first, then the table or chart specification with definition, denominator, timeframe, and reconciliation status. Then method in brief, segments that matter, uncertainty and limits, and the decision the numbers support with owner and date.
