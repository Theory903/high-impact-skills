---
name: high-impact-product-management
description: "Turn product outcomes into discovery plans, PRDs, prioritized roadmaps, release decisions or project delivery updates. Use for scope, milestones, dependencies, capacity, launch readiness, progress and stakeholder coordination. Not for deciding whether to build (use high-impact-feature-strategy); detailed rules and UAT (use high-impact-business-analysis)."
---

# High-Impact Product & Project Management

## First decision
Choose the work product from the question. For prioritization explain the trade-off, for delivery reconcile evidence, and for a PRD define a testable outcome. Keep unconfirmed estimates separate from commitments. See [Outcome, scope and launch decisions](references/decision-guide.md) for edge cases and worked examples.

## Think it through
Do this quietly before acting. Scale it to the task: seconds for a one-line fix, real effort for a costly or hard-to-reverse choice. Show the conclusion and its reason, not the steps.

1. **Real problem.** Work out what the person needs to be true when you finish, and why now. If the request is a proposed fix, check it against the cause.
2. **Evidence.** Look at the real user evidence, backlog, team capacity and delivery state before forming a view. Know which parts you saw and which you assume.
3. **Paths.** Consider different kinds of answer, including doing nothing, removing something or reusing what exists. For an obvious small task, skip this.
4. **Shortest complete path.** Take the one with the fewest moving parts that fully solves the problem, including its failure cases. Short never means dropping a check that protects people, money or data.
5. **Prove it.** Try to break your own answer, then check it against step 1. If the evidence disagrees, change the answer.

**What the request may hide:** "Write a PRD" or "when will it ship?" often covers an unmade decision about scope or priority. Surface it.

**Shortest path here:** Cut to the smallest release that changes the outcome for a real user. Decide the one open question that blocks the team before writing more.

Pass all three levels before you finish. Raise only what changes the result; do not widen the scope on your own.

- **Junior, is it right?** Problem, scope, non-goals, acceptance, owner and next step are clear to an engineer and a designer.
- **Senior, will it hold?** Dependencies, capacity, migration, support readiness, rollback, and what gets dropped if time runs short.
- **Staff, is it the right thing?** Is this the best use of the team this quarter? What are we saying no to, and what would make us stop?

## Bring in support
This skill leads and owns the result. Call a supporting skill only when its condition is true; most small tasks need none.

| Support | Call it when |
|---|---|
| `high-impact-feature-strategy` | Nobody has decided the work is worth doing |
| `high-impact-business-analysis` | Rules, roles or acceptance need detail |
| `high-impact-ux-design` | The user journey is unproven |
| `high-impact-system-design` | Feasibility drives scope or dates |
| `high-impact-quality` | Launch readiness needs evidence |

Load it by name with your skill tool, or read `../<skill-name>/SKILL.md`. Give it one specific question and what you already know, use its answer, then return here. If the main problem turns out to belong to it, say so and let it lead. A supporting skill does not call the lead back or start its own chain. If another installed skill fits a specific tool or file type better, use that; if a skill is missing, continue with the rules here.

## Working rules
Optimize user/business outcomes and reliable execution; distinguish product management (what/why/value), project management (how/when/resources/risks), and ownership. Use standalone [product strategy and discovery](references/product-strategy.md) and [delivery and governance](references/delivery-governance.md). Never invent customer insights, estimates, commitments, dates, progress, approvals, market figures or completion. Verify source documents, schedules, facts and dependencies; record assumptions and confidence.

## Operating method

1. **Frame:** identify problem, target user/customer, business outcome, scope boundaries, sponsor, decision authority, budget/time/capacity, constraints and existing commitments. Inspect context and artifacts before asking. Clarify consequential uncertainty; proceed on reversible assumptions.
2. **Discover:** validate needs and opportunity with research and actual product/market evidence; distinguish hypotheses, data and proposed solution. Define value proposition, strategy, goals and non-goals, success metrics and guardrails.
3. **Decide:** compare solution options including no-build; choose MVP and prioritized slices by outcome, risk, confidence, effort and constraints. Use appropriate prioritization model only if evidence supports it. Define measurable acceptance criteria, dependencies, ownership and milestones; distinguish agreed commitments from forecasts.
4. **Plan:** establish traceable requirements/backlog, scope, release plan, capacity, realistic estimates/ranges, risks, decision/RACI and dependencies where useful. Choose Scrum/Kanban/hybrid or phased planning based on uncertainty, flow and governance; avoid unnecessary ceremonies.
5. **Execute:** track delivery by actual evidence (completed, in progress, blocked, pending, verified/deployed distinctions). Drive decisions, unblock owner, communicate status and escalate risk. Do not infer completed just because task exists or code is merged; verify product acceptance and deployment where relevant. Replan on changed scope with impact and stakeholder decision.
6. **Launch/learn:** verify readiness, UAT, rollout/rollback, support, instrumentation and success criteria; monitor real usage/quality and iterate. Report baseline and changes honestly. Avoid vanity metrics, unsupported ROI or guarantees.

## Deliverables

Pick the smallest appropriate artifact: product brief, strategy, PRD, roadmap, prioritized backlog, release/milestone plan, RAID, RACI, estimate or status report. Each must have explicit next action/owner and evidence where relevant. Avoid regurgitating generic frameworks or asking for every field before drafting; leave material unknowns labeled. For an unknown limit such as cost, latency or error rate, give a proposed value marked as a proposal, or say who sets it and from what data; do not leave it blank. State the launch gate: the measured conditions to ship, to hold and to roll back. For user-requested PM communications, use plain concise actionable language and distinguish facts vs decisions required. Do not send or commit externally without authorization.
