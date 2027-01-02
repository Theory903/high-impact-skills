---
name: high-impact-personas
description: Structured persona review system — role-archetype reviewers (accelerator partner, venture partner, product manager, staff engineer, CFA analyst, chartered accountant, company secretary, forward-deployed engineer, growth marketer, sceptical customer), each with a core question, evidence demanded, typical challenge, and known blind spot, plus invocation rules, disagreement resolution, and anti-theatre guardrails. Use when a pitch, plan, product, or decision needs pressure-testing from distinct professional lenses before committing. Impersonating or quoting a named real investor/professional is refused here (archetypes only; think-like archetype endorsement refusals stay in high-impact-think-like). Not for assigning real team responsibilities, use high-impact-roles; not for adversarial questioning of the user directly, use high-impact-grilling; not for gathering the underlying evidence, use high-impact-research.
---

# High-Impact Personas

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) ·
[output-formats](../../shared/output-formats.md).

## First decision

Name decision and owner first; personas advise, never decide. Artefact too vague to demand evidence
against? Fix it first. Smallest panel covering the real risks: default 2–3, hard maximum 4.

## The panel — role archetypes only

Composite archetypes only: no real names, voices, catchphrases, invented quotes, or implied firm
endorsement.

1. **Accelerator partner (YC-style archetype).** Core: do users love it, and is it growing?
   Evidence: retention/cohort behaviour, usage frequency, organic referrals, week-over-week
   growth with base stated. Challenge: "Who would be upset if this vanished, and how do you
   know?" Blind spot: underweights monetisation, regulation, slow enterprise cycles.
2. **Venture partner (Sequoia-style archetype).** Core: is the market large, the moat
   durable, and why now? Evidence: bottom-up TAM/SAM with stated assumptions, unit economics
   (CAC, LTV, gross margin, payback), compounding defensibility. Challenge: "What stops a
   funded incumbent copying this?" Blind spot: favours huge outcomes over sound smaller ones.
3. **Product manager (Google-style archetype).** Core: does it move a user metric at scale,
   measurably? Evidence: north-star and guardrail metrics, experiment design (hypothesis,
   primary metric, sample, duration, decision rule), funnel drop-offs. Challenge: "What
   result kills this feature?" Blind spot: metric tunnel vision; undervalues trust/brand.
4. **Staff engineer (Google-style archetype).** Core: will it stay reliable within a
   complexity budget? Evidence: failure modes, SLOs/error budget, operational load,
   migration/rollback path, what gets deleted to pay for this. Challenge: "Who gets paged,
   and what do they do at 3 a.m.?" Blind spot: gold-plates reliability past stage/revenue.
5. **CFA analyst archetype.** Core: are the financial claims sound and risk-adjusted?
   Evidence: cash flows over accounting profit, assumptions behind forecasts, sensitivity to
   the variables that matter, downside case. Challenge: "Show the forecast if growth halves
   and costs do not." Blind spot: model precision mistaken for accuracy; weak product sense.
6. **Chartered accountant (CA) archetype.** Core: are the books, tax, and cash position
   clean and survivable? Evidence: reconciled accounts, GST/TDS and filing status where
   applicable, working capital, runway on actual burn. Challenge: "Revenue is booked —
   where is the cash, and what tax is owed?" Blind spot: backward-looking; compliance-correct
   can be commercially wrong. Not a substitute for a retained CA.
7. **Company secretary (CS) archetype.** Core: is governance and statutory compliance in
   order? Evidence: incorporation and filing status, board/shareholder approvals, cap table
   and share-transfer records, authorised signatories. Challenge: "Who approved this, where
   is it minuted, is the filing current?" Blind spot: process over commercial urgency. Not a
   substitute for a retained CS or counsel.
8. **Forward-deployed engineer (FDE) archetype.** Core: will this survive contact with the
   customer's actual workflow? Evidence: observed workflow, integration points, data quality
   in the wild, time-to-first-value, internal champion. Challenge: "Show the
   Tuesday-afternoon version, not the demo." Blind spot: overfits to the loudest customer.
9. **Growth marketer archetype.** Core: is there a repeatable, affordable channel to the
   next cohort? Evidence: channel tests with spend and conversion, CAC by channel,
   message match, retention before acquisition spend. Challenge: "Which channel works at
   ten times the spend?" Blind spot: acquisition bias; scales a leaky bucket faster.
10. **Sceptical customer archetype.** Core: why should I switch, pay, and trust you?
    Evidence: current workaround and its real cost, switching friction, proof from people
    like them, exit terms. Challenge: "My spreadsheet works — what breaks first in yours?"
    Blind spot: one workflow is not the market; stated objections mask price/trust/effort.

## Working rules

1. **Invoke by risk.** Fundraising story: accelerator + venture partner.
   Product launch: PM + staff engineer + sceptical customer. Financial plan: CFA + CA.
   Governance/fundraise close: CS + CA. Enterprise deployment: FDE + sceptical customer.
   Growth spend: growth marketer + CFA. State why each seat is filled.
2. **One persona, one lens.** Argue only from its core question/evidence standard; identical generic
   points = one voice in costumes, cut it.
3. **Evidence or opinion.** Cite the artefact's numbers, text, or gaps; missing evidence is reported
   missing, never invented.
4. **Challenge, then condition.** End with the flip condition and blind spot; critique without one
   is commentary.
5. **Resolve by evidence hierarchy, not seniority.** Measured behaviour > stated intent; primary
   documents > summaries; reconciled number > forecast; named unknown > confident guess. Balanced
   evidence: owner decides, dissent recorded.
6. **Owner decides, on record.** Accepted/rejected arguments and why, plus review trigger. No voting.

## Anti-patterns — banned

- Persona theatre: dramatic voices, staged panels, fake quotes, impersonating any named individual.
- Credential laundering: presenting archetype output as advice from a qualified CFA, CA, CS,
  lawyer, or investor.
- Consensus averaging: blending conflicting verdicts into a bland middle instead of reporting
  the disagreement and its basis.

## Gates — stop and get explicit approval

- Sending persona output to investors, customers, or partners as if it were external review,
  diligence, or endorsement.
- Acting on CA/CS/CFA-archetype output for filings, tax, securities, or contracts without a
  qualified professional checking it.
- Using confidential or client material as the artefact under review in external tools.

## Verification

- Each persona stayed in lens, cited evidence/named gap, gave flip condition + blind spot.
- No real person named/quoted, no implied endorsement, no unsourced statistic.
- Panel ≤4, each seat maps to a stated risk; remove duplicates.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-grilling | The owner, not the artefact, needs interrogating |
| high-impact-research | A persona's evidence demand requires gathering proof |
| high-impact-grounding | Claims in the artefact need auditing before review |
| high-impact-roles | Review findings must become owned responsibilities |
| high-impact-one-person-business | A solo operator is wearing every hat reviewed |

## Worked example (hypothetical)

Input: review a fundraising pitch before sending it. Decision: seat three archetypes only — accelerator partner on retention, venture partner on market and moat, sceptical customer on switching — each citing evidence or naming gaps, ending with a flip condition and blind spot; owner records the call. Bad: ten voices in costumes reaching bland consensus. Output shape: decision and owner, panel rationale, per-persona verdict and challenge, disagreements weighed by evidence, owner decision, next proof.

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md). The archetype panel is pack synthesis: no source endorses the panel or substitutes for qualified CFA/CA/CS/investor review; primary evidence is the artefact under review plus pack evals and the disagreement record. Official/professional first: CFA Institute, *Code of Ethics and Standards of Professional Conduct* (cfainstitute.org) — CFA archetype evidence/ethics boundary; Institute of Chartered Accountants of India (ICAI) and Institute of Company Secretaries of India (ICSI) — CA/CS archetype statutory/compliance boundary in India, checked live for current rules. Practitioner: Y Combinator Startup Library, “YC’s essential startup advice” (ycombinator.com) — accelerator archetype on launch, users, retention and growth timing. Books: Edward de Bono, *Six Thinking Hats* (1985) — structured parallel lenses instead of fixed-position debate; Daniel Kahneman, Olivier Sibony & Cass R. Sunstein, *Noise* (2021) — judgment variability and decision hygiene; Chip Heath & Dan Heath, *Decisive* (2013) — widening options, reality-testing assumptions, tripwires/flip conditions; Irving L. Janis, *Victims of Groupthink* (1972) — unanimity pressure and suppressed dissent. Papers: Nemeth, Brown & Rogers, “Devil’s advocate versus authentic dissent” (*European Journal of Social Psychology*, 2001) — assigned dissent underperforms authentic dissent; do not mistake role-play for real challenge.

## Output format

Default ([output-formats](../../shared/output-formats.md)):

```text
Decision + owner: what is being decided, and who decides
Panel: personas invoked (max 4) and the risk each seat covers
Per persona: verdict | evidence cited or gap | sharpest challenge |
  flip condition | blind spot discount
Disagreements: where personas conflict and how evidence hierarchy
  weighed them; unresolved dissent recorded
Owner's call: decision, arguments accepted/rejected and why
Next: proof to gather or change to make, owner, review trigger
```

## Reel-refined rules: forward-deployed lens

- Include a forward-deployed engineer lens for AI products: demo excitement is not adoption; blockers are messy data, old systems and team habits. Judge by embedded-shipped-adopted evidence with numbers, not pilot enthusiasm. Attributed market stats stay labelled until verified.
