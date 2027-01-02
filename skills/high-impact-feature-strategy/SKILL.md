---
name: high-impact-feature-strategy
description: Decide whether a feature or capability should exist at all, its smallest useful version, or whether to pilot, defer, buy/partner, or kill/retire it — demand evidence versus feasibility, adoption, cost to serve, and opportunity cost. Use for "should we build an AI assistant at all?", build-vs-buy for one capability, and feature kill/keep calls before commitment. Not for roadmap, PRD, milestones, or delivery once approved, use high-impact-product-management; not for requirements/FRD/process rules, use high-impact-business-analysis; not for positioning, moats, or market entry, use high-impact-business-strategy; not for capital allocation or killing a whole product line, use high-impact-thinking-ceo.
---

# High-Impact Feature Strategy

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) ·
[output-formats](../../shared/output-formats.md) ·
[anti-rework](../../shared/anti-rework.md) (standing gate) · approval gates:
[fast-cheap-routing](../../shared/fast-cheap-routing.md). Neighbours:
[product-management](../high-impact-product-management/SKILL.md) ·
[business-analysis](../high-impact-business-analysis/SKILL.md) ·
[business-strategy](../high-impact-business-strategy/SKILL.md) ·
[thinking-ceo](../high-impact-thinking-ceo/SKILL.md).

## First decision

Lead with a decision — invest, pilot, hold, reject, or retire — plus its
strongest uncertainty. Separate customer demand ("will anyone change
behaviour for this?") from technical feasibility ("can we build it?"); a
feasible feature nobody adopts is still a no. Name the lowest-cost credible
experiment that could change the recommendation, and the result that stops
it, before any build estimate is treated as a commitment.

## Working rules

### 1. Understand the job, not the request

- A feature request is one person's guess at a solution. Find who pays, who
  uses, who approves; the trigger; how they cope today and what that costs;
  frequency and severity; desired outcome; strategic fit.
- Separate four things explicitly: problem, proposed feature, hypothesis,
  commitment. Conflating hypothesis with commitment is the commonest failure
  mode here — it turns a guess into a roadmap promise.
- Evidence before opinion: real usage, requests, lost deals, support load.
  Mark which parts you saw and which you assume. Ask material unknowns once,
  after inspecting evidence; proceed on labelled hypotheses if reversible.

### 2. Model the company it lands in

- Segment, pricing/margin, channel, retention/churn, service model,
  constraints, existing modules touched.
- One loud customer's workflow is a services decision, not automatically a
  product feature; price it as such.
- Data ownership, security, legal, platform boundaries are feasibility
  inputs — especially for AI features touching client data.

### 3. Explore options, including not building

- Always compare: do nothing, improve the process, use existing
  functionality or a setting, manual/concierge pilot, integrate/buy/partner,
  build the minimum coherent feature, build the full platform.
- Compare on value, feasibility, usability, viability, ethics, opportunity
  cost, time-to-value, reversibility, and evidence strength. "Competitor has
  it" is not evidence of demand; it is evidence a competitor spent money.
- Shortest complete path wins: fewest moving parts that fully solves the
  problem including failure cases. Short never means dropping a check that
  protects people, money, or data.

### 4. Quantify honestly

- Incremental revenue/retention/cost saving without double-counting or
  unsupported attribution; one-time build/migration; variable cost to serve
  (inference, API, storage, cloud, support, ops); fixed team capacity;
  downside/base/upside, break-even, cash and runway effect.
- Assumptions and formulas explicit; speculative upside never presented as
  guaranteed ROI. State what the team will *not* do instead — opportunity
  cost named, not implied.

### 5. Specify the smallest coherent version

- Segment, use cases/non-goals, actor/access, state, data/provenance,
  integrations, functional/non-functional needs, failure/cancel/retry,
  human review, acceptance, instrumentation, owner.
- Smallest *coherent end-to-end* slice: a demo that cannot survive real
  data/permissions proves nothing; a mock is not production evidence.
- Define adoption and outcome metrics plus guardrails (support load, cost to
  serve, cannibalisation) before launch, with a review date.

### 6. Decide, stage-gate, and be willing to kill

- Decision memo: invest/pilot/hold/reject/retire and why, stage gates,
  capacity and owner, dependencies, rollout/rollback, pricing/enablement.
- **KILL rules (starting points, tune per product):** pilot adoption below
  the pre-agreed threshold at the review date, cost-to-serve above the
  modelled ceiling for two consecutive periods, or support load rising with
  no retention signal — each triggers iterate-or-sunset, not silent
  continuation. A feature with no owner and no review date is already dead;
  say so.
- Retirement is a first-class outcome: migration path, notice, data export,
  what replaces it. Would we still choose this in a year? If not, plan the
  exit now.

### Failure modes

- Building because it is buildable, fashionable (AI-shaped), or requested by
  the loudest voice; demand evidence skipped.
- Smallest version cut so thin it cannot prove or disprove the hypothesis —
  an inconclusive pilot that funds the full build anyway.
- Success measured in shipped output or signups, not adopted behaviour;
  cannibalisation and support cost uncounted.
- No kill criteria agreed upfront, so sunk cost decides.

## Worked example

Input: "Should we build an AI assistant into our invoicing product at all?"
Decision path: job = owners chasing late payments (evidence: support tickets
+ churn interviews, assumed frequency labelled); options compared — reminder
templates (existing), concierge pilot where staff draft chasers with an LLM
for 10 accounts, full in-product assistant. Quantified: inference cost small,
support/review cost dominant; break-even needs retention lift in pilot
cohort. Output shape: recommendation *pilot, do not build yet*; smallest
version = human-reviewed draft chasers for one segment; experiment = 4-week
concierge pilot, success = ≥30% of drafts sent unedited (starting-point
threshold) and faster payment vs matched control; kill = below threshold or
review time exceeds manual baseline; owner, review date, next step named.
Bad version: "AI is the future, competitors shipped it, build the assistant,
measure engagement later." Good version: demand tested before build funded,
kill result specified in advance.

## Gates

- Approval before: committing build capacity, signing buy/partner terms,
  promising the feature to customers, or retiring a feature customers use.
- No invest decision without demand evidence (or a labelled experiment to get
  it), cost-to-serve estimate, named owner, and kill/review criteria.
- Do not fabricate research, feasibility, economics, timelines, or adoption;
  do not authorise spending or deployment — recommend, with evidence.

## Verification

- Re-check: user, problem, evidence, cost, success measure stated; guesses
  marked. Adoption, cannibalisation, support/running cost, edge customers,
  and displaced work considered.
- At review date, compare adoption/outcome/guardrails against the pre-agreed
  thresholds — not against a story invented afterwards. Report misses plainly.

## Bring in support

| Support skill | Call it when |
|---|---|
| [high-impact-product-management](../high-impact-product-management/SKILL.md) | Decision is go — roadmap/PRD/milestones/delivery now lead |
| [high-impact-business-analysis](../high-impact-business-analysis/SKILL.md) | Rules, roles, or workflow detail decide feasibility |
| [high-impact-lazy-smart](../high-impact-lazy-smart/SKILL.md) | Reuse/existing-functionality path might avoid the build |
| [high-impact-thinking-cpo](../high-impact-thinking-cpo/SKILL.md) | Board-style check: is this the right product bet at all |
| [high-impact-startup](../high-impact-startup/SKILL.md) | Whole-company validation, not one feature, is the question |
| high-impact-financial-analysis † | Payback/cash modelling decides it (indexed, no v2 folder) |

## Source map (verify live, cite in output)

Follow [source-of-truth](../../shared/source-of-truth.md): live demand/usage/cost evidence from this product > books below > opinion. No standards body governs feature bets — say so, never invent one. Books: Clayton M. Christensen, Taddy Hall, Karen Dillon & David S. Duncan, *Competing Against Luck* (2016) — frame demand as a job in a circumstance, not a demographic/feature request; Marty Cagan, *Inspired* (2nd ed., 2017) — separate value/usability/feasibility/viability risk, test riskiest first; Eric Ries, *The Lean Startup* (2011) — smallest experiment that can falsify the hypothesis, not a thin inconclusive MVP; Teresa Torres, *Continuous Discovery Habits* (2021) — opportunity mapping/assumption tests when evidence is anecdote-thin. Cite the source actually used for a load-bearing claim; re-verify editions/claims live.

## Top 1% vs average

Average builds what was requested/loudest and measures shipped output; top 1% prices no-build/buy/concierge, pre-commits kill thresholds, measures adopted behaviour + cost-to-serve. Average pilot is designed to succeed (friendly users, movable bar); top 1% pilot can fail cheaply, disconfirming result named before it runs. Average roadmap slot = commitment; top 1% every bet carries owner, review date, displaced work, retire path.


## Output format

Decision first (invest/pilot/hold/reject/retire) + strongest uncertainty.
Then: job and evidence (seen vs assumed), options compared incl. no-build,
smallest coherent version, quantified downside/base/upside with assumptions,
experiment and kill thresholds, owner/review date, gates pending, next step.
