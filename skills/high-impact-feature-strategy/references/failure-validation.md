# Feature failure patterns, experiments and real lessons

| Failure signal | Diagnosis | Validation / prevention |
|---|---|---|
| Customer asked but no adoption | request vs actual job; friction | contextual tasks, usage cohort, pilot/activation |
| Feature doesn't monetize | WTP, buyer mismatch, free alternatives | pricing/packaging test and incremental retention value |
| Product metric improves but harm rises | Goodhart/incentive misuse | quality, consent, support, fairness and guardrails |
| Beautiful demo, broken workflow | mock vs actual integration | E2E real auth, persistence, failure and acceptance |
| AI output untrusted | data quality/leakage, uncertain evidence | baseline, held-out evaluation, human override, provenance |
| Margins deteriorate at scale | variable inference/cloud/ops/returns cost | per-unit cost model, limits, actual cohort contribution |
| Sales promises exceed delivery | unsupported commitments/claims | signed scope, validated demo and acceptance + approvals |
| Product variation fragments code | customer-specific exceptions | canonical rules/config only real variation; measure reuse |
| Feature creates security gap | tenant/auth/data leakage | explicit trust boundaries, negative role and tenant tests |
| Users overwhelmed | cognitive load, poor IA | simplify, task tests, progressive disclosure |
| Integration dependency fails | source contract/retry/idempotency/ownership | failure-mode testing, graceful recovery, observability |
| No owner after release | handoff/service model | SLO, support/cost/incident owner, telemetry |
| Opportunity cost ignored | roadmap/capacity conflict | compare alternatives and scarce time, stage gate |
| Forecast not realized | unsupported adoption/pricing/causality | scenario/holdout, cohort and actual cash tracking |
| Migration harms existing users | legacy workflows/attachment and switching | pilot, opt-in when meaningful, rollback and migration plan |
| Feature sunset unclear | dependencies and data rights | notify/support/export/migrate, guardrails and retention |

## Real cases (historical facts and inferred lenses)

- [New Coke company history](https://www.coca-colacompany.com/about-us/history/the-chronicle-of-coca-cola-a-global-business): taste tests missed attachment to original formula. **Feature lesson:** validate complete context and replacement risk, not isolated metric.
- [Wells Fargo CFPB, 2016](https://www.consumerfinance.gov/archive/newsroom/consumer-financial-protection-bureau-fines-wells-fargo-100-million-widespread-illegal-practice-secretly-opening-unauthorized-accounts/): regulator connected unauthorized accounts to sales incentives. **Feature lesson:** design consent and prevent KPI gaming, track adverse outcomes.
- [Cambridge Analytica FTC, 2019](https://www.ftc.gov/news-events/news/press-releases/2019/12/ftc-issues-opinion-order-against-cambridge-analytica-deceiving-consumers-about-collection-facebook): Commission found deceptive representations related to user data. **Feature lesson:** data provenance, lawful purpose, consent, deletion, no hidden tracking.
- [Theranos SEC, 2018](https://www.sec.gov/newsroom/press-releases/2018-41): charges included misleading technology/business/financial claims. **Feature lesson:** do not sell prototype as validated capability; substantiate demonstrations and readiness.
- [Adobe/Figma CMA cancellation, 2023](https://assets.publishing.service.gov.uk/media/65817670ed3c34000d3bfb42/Notice_of_cancellation_of_merger_reference.pdf): proposed acquisition abandoned. **Feature lesson:** an acquisition/partnership alternative has approval/closing risk and may require a fallback plan.

Do not infer these events prove a particular feature will fail. Use them to define prevention, guardrails, evidence and counterfactuals. Research additional cases from primary sources when relevant; distinguish allegation, settled case and final finding.

## Stage gates

Discovery: documented unmet job and evidence or hypothesis. Pilot: smallest coherent solution, target users and measurable acceptance with harm/cost caps. Build: verified feasibility, scope, owner, economics scenarios, permission and tests. Launch: actual end-to-end behavior, performance/security/accessibility, support/rollback, truthful GTM. Scale: actual adoption, incremental customer/business outcomes, cost/margin and guardrails. Sunset: transparent transition, contract/data rights, migration/export/retention and owner. No “perfect” or production readiness claim without actual proof.
