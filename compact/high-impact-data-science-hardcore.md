---
name: high-impact-data-science-hardcore
source: ../skills/high-impact-data-science-hardcore/SKILL.md
---
# high-impact-data-science-hardcore (compact; full wins)
PURPOSE: decision-grade analysis, wrong=expensive: causal vs correlation, experiment power/MDE/sequential, survival/time-series pitfalls, SQL correctness, uncertainty, Simpson, base rates. USE causal claim|experiment readout|high-stakes number scrutiny.
NOT-FOR / SCOPE: routine analysis/modelling/stats/dashboards/EDA->high-impact-data-science; ML training pipelines->high-impact-ml-coding; funnel maths->high-impact-marketing-hardcore. This=causal identification/experiment validity/adversarial checking.
SHARED: reasoning-protocol, output-formats, fast-cheap-routing gates (../shared/).
LIM: no invented precision: effect/interval/power ONLY computed actual data+design; illustrative labelled illustrative every time.
PF: [ ] claim classified descriptive(what happened)|predictive(will happen)|causal(intervene) BEFORE data EXPECT evidence type matches; descriptive/predictive presented causal=most expensive error
    [ ] decision needs causal + data cannot identify -> say so, design experiment|quasi; never upgrade correlation confident language
1 correlation != effect: name confounders driving both; DAG in words affects-what, collider must-not-condition, mediator must-not-control-away.
2 quasi assumptions stated: diff-in-diff parallel-trends; regression-discontinuity no-manipulation-at-cutoff + speaks near cutoff only; IV moves treatment + outcome only through it. Name, test testable (pre-trends/balance/placebo cutoffs), report conclusion if fails.
3 design experiments BEFORE run: hypothesis/primary metric/randomisation unit/guardrails up front; power+MDE from real baseline variance+traffic; MDE>plausible effect => cannot answer, say BEFORE spending traffic.
4 !CAUT no peeking w/o sequential plan: repeated significance+stop-when-good inflates false positives >>stated; fix sample+wait OR proper sequential adjusted thresholds; report regime; peeked p-value != p-value.
5 survival/time-series: censoring=information !=missing (not-yet-churned != retained-forever); leakage future windows, seasonality/trend as effects, non-stationarity, autocorrelation naive intervals too narrow; split time-ordered BY TIME, never random.
6 SQL correctness=analysis correctness: join fan-out multiplies rows/sums, check row-counts+key-uniqueness before/after every join; NULLs explicit (vanish comparisons/aggregates bias); pin timezones/date-boundaries written; dedupe stated key+tie-break; reconcile totals trusted source BEFORE interpreting.
7 uncertainty not points: headline+interval+what interval excludes (sampling only|measurement+assumption); sensitivity alternate definitions/windows/exclusions; decision flips plausible alt => fragility=finding.
8 Simpson+base rates: reversal every subgroup|aggregate-only => confounding group-mix, report both+which answers decision; anchor base rates pre-update; rare outcome signal=mostly false alarms however accurate.
9 pre-commit+report all: plan metrics/subgroups/exclusions before outcomes where feasible; report null/negative, every metric checked, every deviation; selective=advocacy.
10 LIM precision above.
GATES !WARN G/APPR explicit: experiment withholds/degrades/changes pricing/access/treatment real users; present causal externally|costly/irreversible decision before assumptions+sensitivity shown; analyse personal/sensitive attributes or link datasets re-identification risk.
CHK: [ ] headline reproduced raw independent query path; totals reconcile trusted source
     [ ] assumptions shown pre-trends/balance/placebos quasi; randomisation+sample-ratio experiments
     [ ] sensitivity table definitions/windows/exclusions conclusion movement
     [ ] sceptic pass strongest alternative fair + evidence rules in/out
SUP: high-impact-data-science (routine/modelling/dashboard); high-impact-ml-coding (trained model production); high-impact-marketing-hardcore (funnel/CAC/LTV/channel); high-impact-grilling (premise interrogate first); high-impact-backend-scaling (instrumentation/event volume limits).
OUT: Claim type descriptive/predictive/causal+decision fed | Answer headline+interval 1 line | Design experiment/identification+assumptions | Data source/grain/joins-dedup-timezone/reconciliation | Checks balance/pre-trends/placebos/sample-ratio applicable | Sensitivity definitions/windows/stability | Alternative strongest rival evidence for/against | Not run untestable/unmeasured/power limits | Decision act/wait/run settling experiment.
EX: "email users activate more, scale it" -> causal claim, self-selected openers; balance/pre-trends + randomised holdout sized from baseline, interval not point; BAD openers-vs-non gap. OUT claim-type|headline+interval|design/assumptions|checks|sensitivity|rival|decision.
SRC: SKILL.md Source map (ASA p-value statement > Kohavi/Angrist-Pischke/Cunningham/Pearl-Mackenzie > Johari/Simpson); hierarchy shared/source-of-truth.md — verify live, cite in output.
