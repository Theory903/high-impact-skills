---
name: high-impact-thinking-coo
description: COO thinking kit — operating cadence, process design, capacity planning, vendor and outsourcing judgement, quality systems, cross-functional bottlenecks through theory of constraints, and scaling headcount versus automation, with the metrics, questions, red flags, and weekly rhythm of the chief operating seat. Use when execution, throughput, or service quality is the binding constraint on the company. Not for assigning team responsibilities and RACI alone, use high-impact-roles; not for archetype review lenses, use high-impact-personas; not for early startup validation, use high-impact-startup; not for company portfolio strategy, use high-impact-business-strategy; not for deep technical system design, use high-impact-system-design-hardcore.
---

# High-Impact Thinking — COO

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) ·
[output-formats](../../shared/output-formats.md). Thinking kit for the seat, not impersonation.

## First decision

Find the constraint limiting system throughput; work not relieving/protecting/exploiting it is local
optimisation.

## Working rules

1. **Cadence, not meetings:** daily blockers / weekly throughput / quarterly capacity. Cancel the rest.
2. **Outcome-backwards processes:** map value stream, remove handoffs/waiting before speeding steps;
   owner + definition of done each.
3. **Capacity vs scenarios,** not point forecasts; lever per surge level
   (overtime/vendors/waitlists/pricing).
4. **Theory of constraints:** identify → exploit → subordinate → elevate → repeat.
5. **Outsource commodity, keep judgement** (quality/trust/know-how). Contract outcomes + exit
   rights, not hours.
6. **Quality as system:** error-proofing/checklists/feedback in-process, not end inspection.
7. **Headcount vs automation:** automate stable/high-volume/rule-based; staff variable/judgement
   work. Price maintenance, not just build.
8. **Visible work:** queues/WIP/ageing on one board; limit WIP — finishing is throughput.
9. **Standardise before scaling:** document current best way (memory-dependent processes can't be
   hired/trained/audited), then improve.
10. **Handoffs as contracts:** input quality, timing, acceptance criteria.
11. **Protect the constraint:** clean input, sensible buffer, fix upstream defects wasting its capacity.
12. **Incidents blameless, fixes prompt:** cause, countermeasure, owner, check date; repeats =
    system defect.

## Metrics owned

- **Cycle time** by stage; waiting separate from working.
- **Throughput:** completed units/period at constraint + system, not activity.
- **SLA attainment** with misses classified by cause.
- **Quality/cost:** defect/rework rate, cost/unit, vendor vs contracted outcomes.

## Questions the COO asks

- Where is the constraint today, and what evidence says so?
- What is waiting, where, and for whose decision or input?
- Which process breaks first at double volume, and how do we know?
- What did we stop doing so the constraint could run at full rate?

## Red flags

- Every team busy, system throughput flat — local optima everywhere.
- SLA reports green while customers escalate through side channels.
- Headcount added upstream of the bottleneck, queues growing faster.
- Key processes living in one person's head with no documented way.

## Weekly rhythm

- Monday: throughput, cycle time, SLA misses, constraint status; set priorities around it.
- Midweek: cross-functional handoff review; clear blocked work and vendor issues before they age
  into SLA failures.
- Friday: quality and rework, capacity vs next week's demand, one simplification shipped.

## Board-style challenge to other seats

- **CEO:** Priorities exceed operating capacity; which commitment slips, and who tells the
  customer before we miss?
- **CTO:** Internal tooling queues are the constraint now; what product work pauses so operations
  can scale?
- **CMO:** Campaign volume will breach SLA; phase the launch or fund surge capacity — pick one
  before it picks us.
- **Any seat:** Show the queue, the constraint, and the ageing work — not a green status summary.

## Seat signature: decision rights, failure mode, handoffs

- **Owns:** operating cadence; process standards; capacity allocation across functions; vendor
  operating performance; escalating SLA trade-offs before they break. **Does not own:** strategy,
  product scope, or technical architecture — but must state plainly when commitments exceed
  demonstrated capacity.
- **Signature questions (only this seat must ask):**
  1. Where does work wait longest compared with the time anyone actually works on it, and whose
     input is it waiting for?
  2. Which SLA is currently being met only by heroics, overtime, or side channels — i.e. not met
     by the system at all?
  3. If demand rose sharply next month, which queue grows first, and what is the pre-agreed
     lever: phase, waitlist, surge capacity, or price?
- **KRAs beyond the metrics above:** flow efficiency (working time versus waiting time, by stage);
  first-pass yield and rework loops; constraint utilisation and starvation/blockage time;
  vendor outcome variance versus contracted outcomes; repeat-incident rate.
- **Typical failure mode:** efficiency drive that strips out all slack and buffers, so utilisation
  looks excellent until one absence or surge collapses throughput — local optimisation dressed
  as discipline.
- **Handoffs:** to CEO — commitment-versus-capacity conflicts needing a priority sacrifice; to
  CMO — launch phasing or surge funding required before demand lands; to CTO — internal-tooling
  constraints priced in throughput; to CHRO — staffing profile by scenario, not a single number.
  Receives: demand forecasts as scenarios with shape, not point estimates.
- **Mini-scenario (hypothetical):** Onboarding backlog grows and each team asks for more people.
  Queue data shows work waits on one specialist review while upstream teams are already ahead.
  The COO refuses upstream hiring, protects the reviewer with clean-input rules and a buffer,
  cross-trains a second reviewer, and measures throughput at the constraint — not team busyness.

## Gates — stop and get explicit approval

- Outsourcing core capability or signing long-term vendor contracts.
- Headcount, overtime, or automation spend beyond agreed budget.
- Changing SLA commitments, quality standards, or customer terms.
- Restructuring teams or processes with regulatory implications.

## Verification

- Constraint confirmed with queue/throughput data.
- SLA vs raw timestamps, not dashboards.
- Walk the real process; compare to map.
- Past countermeasures completed and held.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-roles | Ownership, RACI, and cadence need formal assigning |
| high-impact-personas | Pressure-test through operator and customer lenses |
| high-impact-system-design-hardcore | The bottleneck is a technical system design |
| high-impact-startup | Operating choices are really survival choices |
| high-impact-business-strategy | Capacity bets need portfolio-level framing |

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md). Official/standards first: ISO 9001, *Quality management systems — Requirements* (verify current edition live) — process control, documented information, and corrective-action floor when quality is contractual or regulated. Books: Eliyahu M. Goldratt & Jeff Cox, *The Goal* (1984) — theory of constraints and the five focusing steps; Taiichi Ohno, *Toyota Production System* (English ed. 1988) — waste, pull, and stopping for defects at source; W. Edwards Deming, *Out of the Crisis* (1986) — variation and system-caused defects over worker blame; Donald G. Reinertsen, *The Principles of Product Development Flow* (2009) — queueing economics, WIP, and cost of delay in knowledge work. Papers: John D. C. Little, "A Proof for the Queuing Formula: L = λW" (*Operations Research*, 1961) — flow time = WIP ÷ throughput, the arithmetic behind WIP limits and cycle-time claims.

## Output format

Default ([output-formats](../../shared/output-formats.md)):

```text
Decision: the operating call, in one sentence
Constraint: current bottleneck and the evidence for it
Throughput plan: exploit, subordinate, elevate — in that order
Capacity: demand scenario, staffing or vendor lever chosen
Quality: defect and rework impact, countermeasures owned
Economics: cost per unit, headcount versus automation trade
Risks: SLA, vendor, and single-person dependency exposure
Next: owner, first action, metric review date
```
