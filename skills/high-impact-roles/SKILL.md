---
name: high-impact-roles
description: All-roles operating system — founder, product, design, engineering, data, marketing, sales, support, finance, and operations responsibilities with RACI, decision rights and DRIs, handoff briefs and definitions of done, meeting and weekly operating cadence, hiring scorecards and interview loops, escalation paths, and solo-operator role-switching. Use when work crosses functions and ownership, handoffs, or cadence are the problem, or when one person must run every function deliberately. Not for product strategy and roadmapping alone, use high-impact-product-management; not for analysing a business problem or process, use high-impact-business-analysis; not for solo business model and revenue design, use high-impact-one-person-business; not for reviewing an artefact through professional lenses, use high-impact-personas.
---

# High-Impact Roles

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) ·
[output-formats](../../shared/output-formats.md).

## First decision

Ownership or capability? Most cross-functional failure is unowned/duplicated work or unaccepted
handoffs. One accountable owner before process/hires. One person holds every role? Say so; use
solo-operator rules.

## The roles — what each owns

| Role | Owns | Core output |
|---|---|---|
| Founder | Vision, capital, final calls, hiring bar | Decisions, runway, priorities |
| Product (PM) | Problem, roadmap, success metrics | Briefs, prioritised backlog |
| Designer | User experience, interface quality | Flows, prototypes, design system |
| Engineer | Building and running the product | Working, reliable software |
| Data | Measurement, analysis, experimentation | Trusted numbers, decisions informed |
| Marketing | Demand, positioning, channels | Qualified pipeline, brand clarity |
| Sales | Revenue conversations, closing | Signed customers, forecast honesty |
| Support | Customer problems, feedback loop | Resolved tickets, defect signal |
| Finance | Cash, budgets, pricing guardrails | Runway truth, unit economics |
| Ops | Process, vendors, logistics, compliance ops | Things happening on time, quietly |

Roles combine in small teams; accountability never does.

## Working rules

1. **One DRI per outcome** (Directly Responsible Individual): one name, decides within stated
   bounds, owns the result. No DRI = founder by default; surface that cost.
2. **RACI where work crosses roles:** Responsible, Accountable (one name), Consulted (short — long =
   veto queue), Informed. Publish where work happens.
3. **Decision rights in advance** (pricing, roadmap cuts, refunds, hiring, spend threshold):
   decider, consulted, founder-approval line.
4. **Handoff = brief:** goal, context/constraints, inputs/links, definition of done, deadline,
   blocked-trigger. Receiver accepts or pushes back; unaccepted = still sender's.
5. **Define done per role boundary.** PM-to-engineering: problem, acceptance criteria,
   metrics. Engineering-to-support: release notes, known issues, rollback status.
   Sales-to-ops: signed terms, start date, promised exceptions in writing. Done = next role can act
without archaeology.
6. **Weekly cadence:** metrics vs target, commitments, blockers, decisions. Standups only if tightly
   coupled, else async. Meetings: owner, agenda ahead, decisions+DRIs recorded. Cancel decision-free
   recurring meetings.
7. **Feedback loops:** support→product monthly; sales losses→marketing/product; finance flags
   unit-economics drift; data audits reported metrics. Each loop: named owner + cadence.
8. **Hire against a scorecard** (mission, first-period outcomes, must-haves, disqualifiers) written
   pre-interview. Interviewers own rows, score independently in writing first; work sample >
   unstructured chat. Hiring manager = DRI; founder veto only if reserved.
9. **Escalate early with options:** DRI → function lead → founder on deadline risk, spend beyond
   rights, customer harm, deadlock. Carry problem, impact, options, recommendation.
10. **Protect the scarcest role** (often founder/one engineer): delegate, batch approvals, document
    answers once. Process consuming the bottleneck = net loss.

## Solo-operator mode

Failure mode: unlabelled role-switching. Fix structurally:

- **Name the hat:** labelled blocks (build/sell/support/finance-ops/plan), each with a done
  definition, ending in a handoff note (state, next action, open loops).
- **Founder-hat weekly review:** metrics, cash, commitments, what to stop. Support urgency must not
  rewrite the roadmap daily.
- **Batch reactive roles** (support/sales) into fixed templated windows; protect maker blocks.
- **Overflow = hiring/contracting signal;** write the scorecard from the overflow, not a job-board
  template.

## Gates — stop and get explicit approval

- Changing reporting lines, decision rights, or RACI for real teams.
- Hiring, firing, compensation, or offer decisions; scorecards and loops inform, humans
  decide.
- Committing other people's time: new recurring meetings, cadence changes, or handoff
  obligations imposed on a team.
- Representing the operating model to investors, partners, or hires as already in place when
  it is only proposed.

## Verification

- Three live initiatives: one DRI, definition of done, next decision date each — or gap named.
- One handoff traced: brief existed, acceptance explicit.
- Recurring meetings produced decisions/actions in last two instances, else flag to cancel.
- Solo: last week's calendar shows labelled blocks + founder-hat review.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-product-management | Roadmap and product strategy need depth |
| high-impact-business-analysis | A process or business problem needs analysis |
| high-impact-one-person-business | Solo model, offer, and revenue design |
| high-impact-personas | An artefact needs review through role lenses |
| high-impact-grilling | Ownership claims need pressure-testing |

## Output format

Default ([output-formats](../../shared/output-formats.md)):

```text
Verdict: ownership/cadence problem in one line, and the fix
Role map: outcome | DRI (Accountable) | Responsible | Consulted
Decision rights: decision | decider | consulted | approval threshold
Handoffs: boundary | brief contents | definition of done
Cadence: weekly review, standups/async, feedback loops with owners
Escalation: triggers and path, with recommendation requirement
Solo mode (if applicable): hat blocks, handoff notes, overflow signal
Next: first ownership or cadence change, owner, review date
```

## Reel-refined rules: hiring a second

- Every critical function needs a named second/checker; solo operators assign the second role to a checker agent plus human gate, never to the same unchecked process.
