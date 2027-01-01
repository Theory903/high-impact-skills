# KRAs, KPIs, and Metrics

Reference for choosing metrics that change decisions. Organised by
C-suite seat (matching the `high-impact-thinking-*` kits) and by
function. Skill map: [../INDEX.md](../INDEX.md); agent contracts:
[agents-index.md](agents-index.md); reporting shape:
[response-types.md](response-types.md).

## Definitions first

- **KRA (key result area):** a domain an owner is accountable for
  (e.g. "cash survivability" for the CFO). Few per owner; stable.
- **KPI (key performance indicator):** the small set of metrics that
  show whether a KRA is healthy. If everything is a KPI, nothing is.
- **Metric:** any measured quantity. Most metrics are diagnostics,
  not KPIs.
- **North-star metric:** the single metric that best proxies value
  delivered to customers; always paired with guardrails so it cannot
  be gamed by harming quality, trust, or cash.
- **Guardrail metric:** a metric that must not worsen while the
  primary metric improves (e.g. error rate while shipping faster).

**No benchmarks are given in this file.** "Good" values depend on
stage, market, and business model, and invented benchmarks are how
teams optimise for someone else's company. Where an example target
appears it is labelled *illustrative* and must be replaced with a
target derived from your own baseline. Judge a metric by its trend,
its cohort behaviour, and the decision it triggers — not by a number
copied from the internet.

## Vanity vs decision metrics

A **decision metric** has an owner, a cadence, and a pre-agreed action
when it moves. A **vanity metric** goes up and to the right, feels
good, and changes nothing.

| Vanity form | Decision form | Why |
|---|---|---|
| Total registered users | Weekly active users in target segment; cohort retention | Totals never decrease; activity and retention can |
| Page views / impressions | Qualified conversions per channel, with cost | Reach without conversion is expense |
| Followers / likes | Pipeline or revenue attributed with holdout or self-reported source | Applause is not demand |
| Lines of code / story points shipped | Lead time, change failure rate, escaped defects | Output is not outcome |
| Gross merchandise / booked revenue alone | Collected cash, gross margin, refund rate | Booked ≠ banked |
| Average rating with tiny n | Rating distribution with sample size and response rate | Small samples lie politely |
| Model accuracy alone | Metric tied to the decision, by slice, vs baseline | Accuracy can hide harm to a segment |
| Headcount growth | Revenue or outcome per person; regretted attrition | Bigger is not better by default |

Warnings that apply to every table below:

1. **State the denominator and the cohort.** A rate without its base,
   and a growth percentage without its starting value, are not
   evidence.
2. **Averages hide the decision.** Report medians and distributions
   for latency, deal size, and time-to-value; segment before
   concluding (Simpson's paradox is real).
3. **Attribution is a hypothesis.** Last-click and platform-reported
   conversions over-claim. Prefer holdouts, geo tests, or
   incrementality checks before scaling spend.
4. **Goodhart's law:** when a metric becomes the target, it stops
   measuring well. Pair every target with a guardrail and audit the
   behaviour it creates.
5. **Reconcile money metrics to cash and books.** If a dashboard and
   the bank disagree, the bank is right and the dashboard is a bug.
6. **Pre-commit the action.** "If payback exceeds runway, channel
   spend stops" decided in advance beats a debate after the money
   is spent. (Threshold itself: set from your runway — *illustrative*
   until you do.)

## By C-suite seat

### CEO — KRAs: strategy & focus, capital allocation, leadership bar, existential risk

| Metric | Definition | Formula (where standard) | Cadence | Owner |
|---|---|---|---|---|
| Runway | Months until cash-out at planned burn | Cash balance ÷ average monthly net burn | Monthly (weekly if < 6 months, *illustrative* trigger) | CEO/CFO |
| Default-alive check | Whether revenue growth reaches covering costs before cash runs out, on current trajectory | Qualitative test on stated growth + burn assumptions | Monthly | CEO |
| Burn multiple | Cash burned per unit of net new recurring revenue | Net burn ÷ net new ARR (same period) | Quarterly | CEO/CFO |
| Net revenue retention (NRR) | Revenue retained + expanded from existing customers | (Start ARR + expansion − contraction − churn) ÷ start ARR | Monthly/quarterly | CEO/CPO |
| Active priorities per team | Count of simultaneous top priorities | Count; adding one requires removing one | Weekly | CEO |
| Regretted attrition (leaders) | Departures the company wanted to prevent | Regretted leavers ÷ average headcount | Quarterly | CEO/CHRO |

### CTO — KRAs: architecture options, reliability, security posture, engineering leverage

| Metric | Definition | Formula | Cadence | Owner |
|---|---|---|---|---|
| Availability vs SLO | Uptime against the service-level objective | Successful requests ÷ total requests (or time-based equivalent) | Weekly | CTO/Eng |
| Error budget consumed | Share of allowed unreliability already spent | (1 − availability) ÷ (1 − SLO) | Weekly | CTO/Eng |
| Change failure rate | Deploys causing incidents or rollback | Failed changes ÷ total changes | Weekly | Eng |
| Lead time for changes | Commit to production | Median elapsed time | Weekly | Eng |
| Mean time to restore (MTTR) | Incident start to service restored | Median across incidents | Per incident + monthly | Eng |
| Cost per request / per active user | Infrastructure + model cost normalised by usage | Total serving cost ÷ requests (or actives) | Monthly | CTO/CFO |
| Open critical vulnerabilities by age | Known severe issues awaiting fix | Count, aged in days | Weekly | CTO/Security |

### CPO — KRAs: product vision & sequencing, discovery quality, outcome metrics

| Metric | Definition | Formula | Cadence | Owner |
|---|---|---|---|---|
| North-star metric | Proxy for customer value delivered | Defined per product; state definition in writing | Weekly | CPO |
| Activation rate | New users reaching first value | Activated users ÷ new users (cohort) | Weekly | Product |
| Cohort retention | Share of a cohort still active at period t | Active at t ÷ cohort size | Weekly/monthly | Product |
| Feature adoption (target segment) | Intended users actually using the feature | Users of feature ÷ target-segment actives | Per release + monthly | Product |
| Experiment decision rate | Experiments ending in a recorded ship/kill call | Decided ÷ concluded experiments | Monthly | CPO |
| Roadmap outcome hit rate | Shipped bets that moved their stated metric | Bets that moved metric ÷ bets shipped with a metric | Quarterly | CPO |

### CMO — KRAs: positioning, demand creation & capture, channel portfolio, creative quality

| Metric | Definition | Formula | Cadence | Owner |
|---|---|---|---|---|
| Qualified pipeline contribution | Pipeline sourced/influenced by marketing, by agreed definition | Sum of qualified opportunities (definition stated) | Monthly | CMO |
| CAC (fully loaded) | Cost to acquire one customer | (Media + tools + allocated people cost) ÷ new customers | Monthly | CMO/CFO |
| CAC payback period | Months of gross profit to recover CAC | CAC ÷ (monthly revenue per customer × gross margin %) | Monthly | CMO/CFO |
| LTV : CAC | Lifetime gross profit vs acquisition cost | LTV (gross-profit basis) ÷ CAC | Quarterly | CMO/CFO |
| Marginal CAC by channel | Cost of the *next* customer as spend scales | Δ spend ÷ Δ customers between spend levels | Per scale decision | Marketing |
| Brand search / direct demand trend | Demand arriving without paid capture | Branded queries, direct sessions (trend, not absolute vanity) | Monthly | CMO |

### COO — KRAs: operating cadence, throughput, quality systems, capacity & vendors

| Metric | Definition | Formula | Cadence | Owner |
|---|---|---|---|---|
| Throughput at constraint | Output rate of the bottleneck step | Units completed ÷ period at the constraint | Weekly | COO |
| Cycle time | Start to finish for the core process | Median elapsed time | Weekly | Operations |
| First-pass yield | Work correct without rework | Units passing first time ÷ total units | Weekly | Operations |
| On-time delivery | Commitments met on promised date | On-time ÷ total commitments | Weekly | Operations |
| Capacity utilisation (bottleneck) | Load vs sustainable capacity at constraint | Demand ÷ demonstrated capacity | Weekly | COO |
| Vendor cost vs outcome | Spend per vendor against the result it buys | Vendor spend ÷ outcome unit (defined per vendor) | Quarterly | COO/CFO |

### CFO — KRAs: cash truth, unit economics, forecast honesty, controls

| Metric | Definition | Formula | Cadence | Owner |
|---|---|---|---|---|
| Cash balance & runway | Cash available; months at planned burn | Cash ÷ average monthly net burn | Weekly/monthly | CFO |
| Net burn | Cash out minus cash in | Cash outflows − cash inflows (period) | Monthly | CFO |
| Gross margin | Revenue left after direct delivery cost | (Revenue − COGS) ÷ revenue | Monthly | CFO |
| Forecast variance | Actual vs forecast, with reasons | (Actual − forecast) ÷ forecast | Monthly | CFO |
| Days sales outstanding (DSO) | Average days to collect receivables | (Receivables ÷ revenue) × days in period | Monthly | Finance |
| Working capital | Short-term liquidity buffer | Current assets − current liabilities | Monthly | CFO |
| Reconciliation status | Books tied to bank/ledgers, on time | Accounts reconciled ÷ accounts due; days to close | Monthly | Finance |

### CHRO — KRAs: org design, hiring system, performance fairness, retention

| Metric | Definition | Formula | Cadence | Owner |
|---|---|---|---|---|
| Time to fill (critical roles) | Requisition open to accepted offer | Median days | Monthly | CHRO |
| Offer acceptance rate | Offers accepted | Accepted ÷ offers extended | Monthly | People |
| Regretted attrition | Departures the company wanted to prevent | Regretted leavers ÷ average headcount | Quarterly | CHRO |
| New-hire ramp success | Hires meeting the bar at first review point | Meeting bar ÷ hires reviewed | Quarterly | CHRO/Managers |
| Calibration spread | Rating distribution consistency across teams | Distribution by team vs company (review, not a target) | Per cycle | CHRO |
| Span / layer check | Reports per manager; org layers | Counts vs design intent | Quarterly | CHRO/COO |

People metrics are signals for inquiry, not targets to hit by
manipulation; small teams make rates volatile — report counts with
rates.

## By function

### Engineering

| Metric | Definition | Formula | Cadence | Owner |
|---|---|---|---|---|
| Escaped defects | Bugs found in production per release/period | Count by severity | Per release | Eng/Quality |
| Test signal quality | Failures that indicate real breakage vs flake | Flaky failures ÷ total failures | Weekly | Eng |
| p50/p95 latency | Typical and tail response time | Percentiles of request latency | Weekly | Eng |
| Eval pass rate (AI features) | Gold-set cases passing, by slice | Passing ÷ total gold cases | Per change | Eng/AI |
| Incident count by cause class | Repeat causes vs novel causes | Count grouped by cause | Monthly | Eng |

### Product

| Metric | Definition | Formula | Cadence | Owner |
|---|---|---|---|---|
| Time to first value | Signup/start to first meaningful outcome | Median elapsed time (cohort) | Weekly | Product |
| Funnel conversion by step | Step-to-step progression, segmented | Step completions ÷ step entries | Weekly | Product |
| Churn rate | Customers lost in period | Churned ÷ customers at period start | Monthly | Product/CFO |
| Support contacts per active user | Product friction signal | Contacts ÷ active users | Weekly | Product/Support |

### Marketing

| Metric | Definition | Formula | Cadence | Owner |
|---|---|---|---|---|
| Conversion rate (qualified) | Visitors/leads becoming qualified | Qualified ÷ entries (state both definitions) | Weekly | Marketing |
| Cost per qualified lead | Spend efficiency at quality bar | Channel spend ÷ qualified leads | Weekly/monthly | Marketing |
| Incrementality lift | Outcome caused by spend, vs holdout | (Exposed − holdout) outcome rate difference | Per test | Marketing/Data |
| Creative test win rate with spend | Tests producing a scaled winner | Scaled winners ÷ tests run; spend per test stated | Monthly | Marketing |
| SEO: clicks & conversions on target queries | Search demand harvested, not just rankings | Search Console clicks; conversions from organic | Monthly | Marketing/SEO |

### Sales

| Metric | Definition | Formula | Cadence | Owner |
|---|---|---|---|---|
| Pipeline coverage | Open qualified pipeline vs target | Qualified pipeline value ÷ period target | Weekly | Sales |
| Stage conversion rates | Progression between defined stages | Stage exits forward ÷ stage entries | Monthly | Sales |
| Win rate (qualified) | Closed-won among qualified opportunities | Won ÷ (won + lost) qualified | Monthly | Sales |
| Sales cycle length | First qualified contact to close | Median days | Monthly | Sales |
| Average contract value (ACV) | Annualised value per contract | Total contract value ÷ contracts (annualised) | Monthly | Sales/Finance |

Coverage and win-rate definitions must be written down; inflating
pipeline with unqualified deals is the classic way both metrics lie.

### Support

| Metric | Definition | Formula | Cadence | Owner |
|---|---|---|---|---|
| First response time | Ticket open to first human reply | Median elapsed time | Weekly | Support |
| Resolution time | Open to resolved | Median, by severity | Weekly | Support |
| Reopen rate | Resolved tickets reopened | Reopened ÷ resolved | Weekly | Support |
| CSAT with response rate | Satisfaction among respondents | Satisfied ÷ responses; responses ÷ tickets sent | Weekly | Support |
| Deflection with proof | Self-serve resolutions verified, not assumed | Verified self-resolved ÷ self-serve sessions | Monthly | Support/Product |

### Finance

| Metric | Definition | Formula | Cadence | Owner |
|---|---|---|---|---|
| LTV (gross-profit basis) | Expected lifetime gross profit per customer | (Monthly revenue × gross margin %) ÷ monthly churn rate — assumptions stated | Quarterly | Finance |
| Contribution margin per order/customer | What remains after variable costs | Revenue − variable costs (per unit) | Monthly | Finance |
| Budget variance by line | Spend vs plan with owner commentary | (Actual − budget) ÷ budget | Monthly | Finance/Owners |
| Cash conversion | Profit turning into cash | Operating cash flow ÷ operating profit (watch sign/period effects) | Quarterly | CFO |
| Compliance calendar hit rate | Filings/payments made on time | On-time ÷ due (GST/TDS/board filings where applicable) | Monthly | Finance/CS lens |

LTV formula above assumes constant churn and margin; state when that
assumption is false and prefer cohort-observed LTV where data allows.

### Data

| Metric | Definition | Formula | Cadence | Owner |
|---|---|---|---|---|
| Metric definition coverage | Key metrics with written definition + owner | Defined ÷ key metrics in use | Quarterly | Data |
| Data freshness vs SLA | Pipelines landing on time | On-time runs ÷ total runs | Weekly | Data/Eng |
| Experiment power discipline | Tests run with pre-stated MDE and duration | Tests with pre-registration ÷ tests run | Monthly | Data/Product |
| Decision reversal rate | Decisions reopened for data errors | Reopened ÷ decisions logged | Quarterly | Data |
| Model drift signal | Input/output distribution shift vs training baseline | Stated drift statistic vs pre-set review trigger (*illustrative* until set from baseline) | Weekly/monthly | Data/ML |

## Choosing a metric set (the short method)

1. Name the decision and its owner before naming metrics.
2. Pick one primary metric, one or two guardrails, and the diagnostic
   metrics that explain movement. Stop there.
3. Write each definition, denominator, cohort, and source. If two
   people compute it differently, it is not yet a metric.
4. Set cadence to the speed of the decision, not the speed of the
   dashboard.
5. Pre-commit the action threshold from your own baseline and runway.
   Label any borrowed or guessed target *illustrative* until your
   data replaces it.
6. Review the set quarterly: retire metrics nobody acted on; a metric
   with no decision attached is reporting theatre.
