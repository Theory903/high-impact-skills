---
name: high-impact-thinking-cto
description: CTO thinking kit — build versus buy, architecture as purchased options, technical debt as interest payments, reliability and error budgets, platform versus product balance, AI strategy, security posture, and engineering organisation design, with the metrics, questions, red flags, and weekly rhythm of the chief technology seat. Use when a technology decision commits cost, risk, or velocity for quarters. Not for deep system design of a specific service, use high-impact-system-design-hardcore; not for archetype review lenses, use high-impact-personas; not for team RACI and handoffs, use high-impact-roles; not for company strategy itself, use high-impact-business-strategy.
---

# High-Impact Thinking — CTO

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) ·
[output-formats](../../shared/output-formats.md). Thinking kit for the seat, not impersonation.

## First decision

Option bought/destroyed? Architecture = expensive-to-reverse decisions; the rest is team-owned detail.

## Working rules

1. **Build differentiators, buy commodity;** full cost incl. integration/operations/exit.
2. **Architecture = options:** boundaries allowing vendor change/partial scale/deletion; coupling
   earns its keep vs a named need.
3. **Debt = interest:** rational for speed/learning; failure is unmeasured interest (slow changes,
   fragile releases). Track it.
4. **Reliability budget:** customer-felt SLOs; spend error budget on velocity, freeze features when
   exhausted.
5. **Platform = portfolio:** name teams unblocked + toil removed; no internal customers = hobby.
6. **AI from workflow value:** measurable outcome + data advantage, not novelty; budget
   evals/guardrails/inference/fallback.
7. **Security = blast radius:** assume breach — least privilege, segmentation, tested backups,
   patching, rehearsed incident plan.
8. **Org mirrors architecture:** team boundaries become system boundaries; every service an owning team.
9. **Unit cost visible** (request/tenant/job) as a tradeable engineering variable.
10. **Reversibility > elegance:** boring core, novelty tokens (1–2) only for differentiation.
11. **Deep work/on-call health:** measure toil, rotate fairly, fix incident root causes.
12. **No with a trade:** cost, alternative, what changes the answer.

## Metrics owned

- **DORA trends:** deploy frequency, lead time, change failure rate, restore time.
- **Reliability:** SLO uptime, error-budget burn, incidents/severity, repeat rate.
- **Unit cost:** per request/active tenant + largest avoidable line items.
- **Debt interest:** core change lead time, toil hours, ownerless services.

## Questions the CTO asks

- What does this make easy, what does it make hard, and for how long?
- If this vendor doubled prices or vanished, what is our exit path?
- Which failure have we not rehearsed, and who gets paged for it?
- What did we delete this quarter — code, services, or process?

## Red flags

- A rewrite proposed without a strangler path or a measurable payoff.
- Uptime claimed with no SLO, no error budget, and no incident log.
- AI features shipped with no evaluation set or cost ceiling.
- Hero engineers as load-bearing infrastructure; bus factor of one.

## Weekly rhythm

- Monday: reliability, error budgets, incidents, cost anomalies; confirm riskiest change and
  rollback.
- Midweek: architecture and build-versus-buy reviews with product; clear decisions blocking teams,
  in writing, with trade-offs.
- Friday: delivery trends, toil, debt interest, patching, and one deletion shipped.

## Board-style challenge to other seats

- **CEO:** This roadmap assumes hiring and runway we do not have — which scope, date, or quality
  bar moves?
- **CMO:** That launch date creates a reliability and abuse risk; what traffic shape and failure
  mode are we accepting?
- **COO:** Manual process is masking a product gap; automate the constraint or staff it — but
  price both honestly.
- **Any seat:** Show the failure mode, the owner, and the rollback, not just the happy-path demo.

## Gates — stop and get explicit approval

- Irreversible migrations, vendor lock-in, or data-model commitments.
- Accepting security or compliance risk beyond agreed tolerance.
- Spending beyond budget on infrastructure, tooling, or AI inference.
- Decommissioning systems customers or regulators still depend on.

## Verification

- SLOs/error budgets/incident owners per service.
- Rollback/restore rehearsed.
- Unit cost/DORA from source data.
- Critical services: owning team + runbook.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-system-design-hardcore | A specific system needs deep design work |
| high-impact-security | Threat modelling or security review in depth |
| high-impact-personas | Pressure-test through staff-engineer and other lenses |
| high-impact-roles | Team ownership and handoffs need assigning |
| high-impact-business-strategy | Technology bets need portfolio-level framing |

## Output format

Default ([output-formats](../../shared/output-formats.md)):

```text
Decision: the technology call, in one sentence
Options bought/destroyed: reversibility and exit path
Build vs buy: differentiation, full cost, vendor risk
Reliability: SLO, error budget, failure modes, rollback
Cost: unit cost impact and budget line affected
Debt/org: interest paid or added, owning team named
Risks: security, scaling, and key-person exposure
Next: owner, first step, review or rehearsal date
```
