---
name: high-impact-product-management
description: Turn an approved product outcome into a roadmap, PRD, prioritised backlog, milestones, and delivery — scope, sequencing, dependencies, capacity, launch readiness, and stakeholder coordination. Use for "write the PRD", "what ships this quarter and in what order", release/milestone plans, and delivery status. Not for deciding whether a feature should exist or its smallest version, use high-impact-feature-strategy; not for detailed requirements, FRD, business rules, or UAT traceability, use high-impact-business-analysis; not for board-style product vision review, use high-impact-thinking-cpo.
---

# High-Impact Product Management

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) ·
[output-formats](../../shared/output-formats.md) ·
[anti-rework](../../shared/anti-rework.md) (standing gate) · approval gates:
[fast-cheap-routing](../../shared/fast-cheap-routing.md). Neighbours:
[feature-strategy](../high-impact-feature-strategy/SKILL.md) ·
[business-analysis](../high-impact-business-analysis/SKILL.md) ·
[thinking-cpo](../high-impact-thinking-cpo/SKILL.md) ·
[forward-deployed](../high-impact-forward-deployed/SKILL.md).

## First decision

Choose the work product from the question: prioritisation needs the
trade-off stated, delivery needs evidence reconciled, a PRD needs a testable
outcome. "Write a PRD" and "when will it ship?" usually hide an unmade scope
or priority decision — surface and decide that one blocking question before
writing more. Keep unconfirmed estimates visibly separate from commitments.

## Working rules

### 1. Frame before planning

- Problem, target user/customer, business outcome, scope boundaries and
  non-goals, sponsor, decision authority, budget/time/capacity, constraints,
  existing commitments. Inspect context and artifacts before asking.
- Distinguish product management (what/why/value), project management
  (how/when/resources/risks), and ownership (who answers for the outcome).
  One named owner per outcome; shared ownership means no owner.
- Clarify consequential uncertainty; proceed on reversible assumptions,
  labelled as such.

### 2. Discover just enough to sequence honestly

- Validate needs with research and actual product/market evidence;
  distinguish hypotheses, data, and proposed solution. If nobody has decided
  the work is worth doing, that is feature-strategy's call — route back
  instead of laundering the decision into a roadmap.
- Define value proposition, goals and non-goals, success metrics and
  guardrails before slices are cut.

### 3. Decide scope and sequence

- Compare solution options including no-build (once, briefly — the
  exist/kill decision itself belongs to feature-strategy). Choose MVP and
  prioritised slices by outcome, risk, confidence, effort, and constraints.
- Use a prioritisation model only if evidence supports it; a scoring sheet
  over invented inputs is theatre. State what gets dropped if time runs
  short, in advance.
- Measurable acceptance criteria, dependencies, ownership, milestones.
  Milestones are outcome/learning checkpoints, not date-plus-feature
  promises. Distinguish agreed commitments from forecasts in writing.

### 4. Plan to capacity, not to hope

- Traceable backlog, release plan, realistic estimate ranges (never single
  -point dates for uncertain work), risks, decision log/RACI and dependencies
  where useful. Choose Scrum/Kanban/hybrid or phased planning by uncertainty
  and governance need; avoid unnecessary ceremonies.
- Capacity maths shown: team capacity minus support/on-call/meeting load
  (starting point: plan at 60–70% of nominal capacity, tune from actuals).
  A roadmap that needs 100% is a wish.
- For an unknown limit (cost, latency, error rate), propose a value marked
  as a proposal, or name who sets it and from what data. Never leave it blank.

### 5. Execute on evidence

- Track delivery by actual evidence: completed, in progress, blocked,
  pending, verified/deployed are different states. Code merged ≠ accepted ≠
  deployed ≠ adopted. Do not infer completion from a task existing.
- Drive decisions, unblock owners, communicate status, escalate risk early.
  Replan on changed scope with impact and a stakeholder decision — never
  absorb scope silently and let the date slip quietly.

### 6. Launch, learn, report honestly

- Launch gate stated upfront: measured conditions to ship, to hold, and to
  roll back. Verify readiness, UAT, rollout/rollback, support readiness,
  instrumentation, success criteria before launch, not after.
- Monitor real usage and quality; report baseline and change honestly.
  Avoid vanity metrics, unsupported ROI, and guarantees.

### Deliverables

Pick the smallest appropriate artifact: product brief, PRD, roadmap,
prioritised backlog, release/milestone plan, RAID, RACI, estimate, or status
report. Each carries explicit next action, owner, and evidence. Do not
regurgitate generic frameworks or demand every field before drafting; label
material unknowns. Plain, concise, actionable language; facts separated from
decisions required. Do not send or commit externally without authorisation.

### Failure modes

- Roadmap as a date/feature promise with no learning milestones, no non-goals,
  and no drop list — first slip destroys trust in all of it.
- PRD written to avoid deciding: every stakeholder's request included, no
  trade-off named, engineers left to prioritise by accident.
- Status green until launch week because merged was counted as done and
  blocked work was not escalated.
- Estimates presented as commitments; capacity assumed at 100%.

## Worked example

Input: "Write the PRD and roadmap for payments v2, ship this quarter."
Decision path: blocking question surfaced — which segment and outcome first
(failed-payment recovery vs new methods)? Sponsor decides recovery.
Output shape: PRD with problem/evidence, scope and non-goals, slices ordered
by outcome/risk (retry logic → dunning emails → new methods deferred),
acceptance criteria per slice, capacity maths with ranges, milestones as
learning checkpoints, launch gate (ship/hold/rollback conditions), drop list
if time short, owner and next decision date. Bad version: 30-page PRD listing
every requested payment feature with a single ship date. Good version:
smallest release that changes the outcome for a real user, sequenced, with
trade-offs and unknowns labelled.

## Gates

- Approval before: committing dates or scope externally, cutting agreed
  scope, launching, or rolling back a customer-facing release.
- No roadmap without non-goals, capacity basis, and a drop list; no launch
  without ship/hold/rollback conditions and support readiness.
- Never invent customer insights, estimates, commitments, dates, progress,
  approvals, or completion.

## Verification

- Problem, scope, non-goals, acceptance, owner, next step clear to an
  engineer and a designer. Dependencies, migration, support, rollback, and
  drop list checked.
- Status reconciled against evidence (verified/deployed/adopted), forecast
  versus actuals compared, and the quarter's "saying no to" list reviewed.

## Bring in support

| Support skill | Call it when |
|---|---|
| [high-impact-feature-strategy](../high-impact-feature-strategy/SKILL.md) | Nobody has decided the work is worth doing / smallest version |
| [high-impact-business-analysis](../high-impact-business-analysis/SKILL.md) | Rules, roles, FRD, or UAT detail needed inside the PRD |
| [high-impact-forward-deployed](../high-impact-forward-deployed/SKILL.md) | Delivery is embedded in one client's real workflow |
| [high-impact-design-taste](../high-impact-design-taste/SKILL.md) | Journey/page quality judgement blocks launch readiness |
| [high-impact-thinking-cpo](../high-impact-thinking-cpo/SKILL.md) | Board-style vision-versus-roadmap review, not day-to-day delivery |
| high-impact-quality † | Testing/release-confidence evidence needed (indexed, no v2 folder) |

## Source map (verify live, cite in output)

Follow [source-of-truth](../../shared/source-of-truth.md): this team's live capacity/dependency/outcome data > sources below > template habit. Official: Ken Schwaber & Jeff Sutherland, *The Scrum Guide* (2020, scrumguides.org) — cadence/accountabilities only when Scrum is actually adopted, never proof a roadmap is right. Books: Marty Cagan & Chris Jones, *Empowered* (2020) — teams given problems/outcomes vs feature backlogs; Melissa Perri, *Escaping the Build Trap* (2018) — output-vs-outcome diagnosis when velocity is green and nothing improves; C. Todd Lombardo, Bruce McCarthy, Evan Ryan & Michael Connors, *Product Roadmaps Relaunched* (2017) — roadmap as intent/themes/horizons with confidence stated, not dated promises; Ryan Singer, *Shape Up* (Basecamp, 2019) — appetite/time-boxed shaped bets vs estimation-led planning. Cite the source actually used; re-verify versions/claims live.

## Top 1% vs average

Average roadmap = dated feature list, status = % complete, surprises absorbed silently; top 1% horizons carry confidence, scope flexes before dates, slippage renegotiates the bet openly. Average prioritises by stakeholder volume/score theatre; top 1% sequences by dependency + risk retired per week + outcome evidence, says no with displaced work named. Average launch = shipped; top 1% launch includes support, migration, guardrails, rollback, and a review that can kill it.


## Output format

Work product named first (PRD/roadmap/plan/status), then outcome, scope and
non-goals, slices in order with acceptance criteria, capacity basis and
estimate ranges, milestones, dependencies/risks, launch gate, drop list,
decisions required, owner and next step/date. Estimates labelled forecast or
commitment.
