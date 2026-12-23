# Project execution, governance and communication

| Need | Appropriate method | Guardrail |
|---|---|---|
| Deliver uncertain product increment | Iterative discovery/delivery, Scrum if cadence fits | Evidence-based sprint goal; no fake velocity commitment |
| Continuous incoming work | Kanban, WIP limits, visible flow | Track cycle/lead time, blockers, aging; don't confuse utilization with throughput |
| Fixed dependencies/compliance phase | Milestone/phased plan with decision gates | Explicit acceptance, dependencies and lead times |
| Estimation | Ranges, analogous/relative estimates, historical throughput | No fabricated velocity or false precision; expose assumptions |
| Critical sequence | Dependency graph, critical path if durations known | Verify availability/constraints, slack and risk |
| Capacity | Available hours/skill, leave, operational load, buffer | Do not assume headcount × theoretical hours = delivery capacity |
| Stakeholders | Stakeholder map, communication plan, RACI/DACI | One accountable/decision owner where needed; avoid excessive meetings |
| Risks | RAID: risks, assumptions, issues, dependencies; risk likelihood/impact | Distinguish future risk vs actual issue, owner/mitigation/date |
| Change control | Baseline scope, change impact, decision, revised plan | Record approval and tradeoffs, don't blame without evidence |
| Scope control | MVP and non-goals, acceptance, backlog triage | No unapproved commitments, separate bugs from new requests |
| Release | Readiness checklist, UAT, go/no-go, rollback, support | Actual evidence from QA/system, not merged tasks |
| EOD/weekly/client report | Outcome, completed verified, in-progress, blockers, decisions, next | Use facts/dates, owner, ETA confidence; no vague filler |
| Retrospective | Outcome vs plan, bottleneck, improvement experiment | Blameless evidence; actionable owner and follow-up |
| Incident coordination | Impact, containment, recovery, comms, follow-up | Separate facts from hypotheses; postmortem root cause not blame |

## Plan and status contracts

| Deliverable / milestone | Scope/acceptance | Owner | Dependencies | Forecast or committed date + confidence | Current evidence | Status / risk / next |
|---|---|---|---|---|---|---|

Use actual calendar timezone and working-day assumptions; mark TBD, unavailable or estimate. Show done/verified, in progress, blocked, pending and deferred separately. Do not aggregate percent complete without meaningful denominator and evidence.

RAID: ID, type, description/evidence, likelihood/impact (risk), owner, mitigation/decision, due, status. Decision log: date, question, alternatives, decision/owner, rationale, impact, follow-up. Meeting: goal, material pre-read, decisions needed, attendees, timeboxes, follow-up action/owner/due; no invented attendees/commitment.

Client/stakeholder update: brief current outcome, verified changes, pending/blocking items, decision requested, ownership/date. Keep honest difference between planned, implemented, QA-verified, UAT-approved and live. Avoid sending messages on user's behalf unless authorized. Review deliverable against requested scope and source; state where not verified.
