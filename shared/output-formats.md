# Output Formats

Canonical format definitions for the pack: universal rules plus every
format's exact headers and what each header must contain.
[response-types.md](response-types.md) selects which type a situation
needs and lists its header order; definitions live only here.
Reasoning: [reasoning-protocol.md](reasoning-protocol.md). Sources:
[source-of-truth.md](source-of-truth.md). Metrics:
[kra-kpi-metrics.md](kra-kpi-metrics.md). Who checks:
[agents-index.md](agents-index.md).

## Universal rules

Every output, whatever the format:

1. **Lead with the answer.** First header's content is the conclusion,
   verdict, result, or ask — never background or process narration.
2. **Exact header order.** Use the format's headers, in order, with
   those names. Omit one only when genuinely empty, saying "none";
   `Not run`/`Not checked`, `Risks`, and `Next` are never omitted.
3. **Show proof.** Load-bearing claims name evidence: file, query,
   test output, measurement, source. "Trust me" is not a format.
4. **Label certainty.** Measured fact, sampled observation, and
   assumption kept separate, never blended into one confident voice.
5. **No invented numbers.** Figures trace to a named source or are
   labelled *illustrative*; no invented benchmarks, logos,
   testimonials, or results.
6. **Length discipline.** Shortest complete version; tables for 3+
   items sharing attributes. A section over a screen usually means
   the wrong type, or two tasks.
7. **End with next.** One concrete action, its owner, what would
   change the conclusion; approval-gated actions name the gate.

Mixed outputs pick the primary format and borrow a section; they do
not invent a new structure.

## Evidence trail (articles, reports, specialist outputs)

Any article, report, or specialist output resting on external claims
carries an evidence trail, even when its format lists no Proof or
Evidence header — add it before `Risks`/`Next`. Per
[source-of-truth.md](source-of-truth.md): every load-bearing claim
cited to its exact source (tier, date/version, accessed date for
volatile facts) inline or in a claim | source | strength table;
strength labelled *verified / plausible / unproven*; thin or
contested evidence and counter-evidence shown, not smoothed; what
would change the conclusion named. No invented citations, DOIs,
quotes, page numbers, or editions. High stakes with a load-bearing
claim unsourced or tier-5-only: the output says so and downgrades
or removes the claim — it does not ship in a confident voice.

## Decision

Choosing between options, including do-nothing.

- **Decision:** chosen option, one sentence.
- **Why:** the two or three reasons that actually decided it.
- **Options:** table — option | upside | downside | cost | reversibility.
- **Rejected and why:** especially do-nothing.
- **Proof:** evidence relied on, with sources.
- **Not run / unknown:** unchecked before deciding.
- **Risks:** what would make this decision wrong.
- **Next:** first action, owner, review trigger.

## Code

Implementation work and changes (response type: Code change). Never
claim a test passed that was not executed; show the command that
would prove it.

- **Result:** what now works that did not before, one line.
- **Changes:** table — file | change | reason.
- **How to run:** exact commands, in order, copy-pasteable.
- **Verification:** tests/checks run, actual output summarised
  honestly (pass/fail/not run); checker named, checker ≠ builder.
- **Not run:** untested paths, environments, edge cases.
- **Risks:** regressions, migrations, follow-ups created.
- **Next:** smallest follow-up or "none"; merge/deploy gate named.

## Audit

Reviewing a site, repo, funnel, design, books, or operation.
Severity earned: "critical" = loses money, data, trust, or access.

- **Verdict:** overall state, one or two sentences.
- **Findings:** table — # | finding | evidence | impact | effort |
  fix, ordered by impact, not discovery order.
- **What is working:** strengths to protect.
- **Proof:** screenshots, exports, queries, measurements per finding.
- **Not checked:** scope excluded and why.
- **Risks:** what this audit method cannot see.
- **Next:** top three fixes in order, with owners.

## Plan

Work sequenced over time. A plan without a stop condition is a wish.

- **Goal:** outcome and how success will be recognised.
- **Steps:** table — step | owner | output | depends on | done when.
- **Milestones:** dated checkpoints, each with a go/no-go signal.
- **Assumptions:** listed, with the cost if each is wrong.
- **Not planned:** explicitly out of scope.
- **Risks:** top risks with mitigations, not a generic list.
- **Stop condition:** when to abandon or shrink (KILL rule).
- **Next:** first step, startable today.

## Report

Results of work already done: campaigns, experiments, periods.

- **Headline result:** the number or outcome that matters most.
- **Results:** table — metric | before | after | change | source.
- **What drove it:** evidence-backed causes, separated from guesses.
- **What did not move:** flat or negative results, reported equally.
- **Not measured:** instrumentation or coverage gaps.
- **Risks:** sampling limits, seasonality, attribution doubts.
- **Next:** continue, change, or stop — with the reason.

## Pitch

Asking a buyer, partner, investor, or audience for commitment.
Public copy follows Marketing instead.

- **Hook:** the buyer's problem in their words, one line.
- **Offer:** deliverable, scope, timeline, price or price logic.
- **Proof:** finished work/results, only what can be shown with
  consent and verified.
- **Why now / why this seller:** specific, not superlative.
- **Risk reversal:** pilot scope, guarantee, or exit terms if any.
- **Not included:** exclusions stated before they become disputes.
- **Next:** one low-friction action with a date; sending is an
  approval gate.

## Marketing

Public copy: pages, posts, ads, emails. Copy that could sit
unchanged on a competitor's page fails; rewrite until it could only
be this offer.

- **Audience and job:** who it is for, what it must make them do.
- **Headline options:** three, each with its angle.
- **Body copy:** final text, ready to publish, no placeholders.
- **Proof elements:** claims paired with evidence or removed.
- **Compliance check:** consent basis, opt-out, claim legality,
  platform rules — confirmed, not assumed.
- **Not claimed:** tempting claims left out, and why.
- **Next:** where/when it publishes, how response is measured.

## Research

A decision needs evidence before committing (chain 11,
[../GUIDE.md](../GUIDE.md)). Unknowns labelled, never filled.

- **Answer:** what is true as far as evidence goes, confidence stated.
- **Evidence:** table — claim | source (primary first) | date |
  strength (verified / plausible / unproven, per
  [source-of-truth.md](source-of-truth.md)). Contradictions and
  counter-evidence shown, not averaged away.
- **Inference:** conclusions from evidence, labelled, separated
  from sourced fact.
- **Unknowns:** what could not be established, what would establish it.
- **Not checked:** sources/angles deliberately excluded.
- **Risks:** how the synthesis could be wrong (stale, biased,
  single-source).
- **Next:** decision this feeds, or next evidence to gather.

## Board review

Governance review of performance, cash, and risk (chains 7, 15, 17);
extends Report. Bad news first, with a plan.

- **Headline:** state of the company in 2–3 sentences, worst news
  included.
- **Numbers:** table — metric | actual | plan/forecast | variance |
  source; actuals reconcile to books/cash.
- **What drove it:** evidence-backed causes, separated from guesses.
- **Risks and existential exposures:** single-customer, platform,
  key-person, regulatory, cash concentration; owner and mitigation
  funded or explicitly unfunded.
- **Decisions needed:** table — decision | options | recommendation |
  needed by.
- **Not measured / unknown:** gaps not to be mistaken for safety.
- **Next:** commitments before next review, owners and dates.

## Incident

Production failure, security exposure, data loss, or broken customer
commitment (chain 2). Reproduction and blast radius before
root-cause storytelling.

- **Status:** what is broken, who is affected, since when, current
  state (ongoing/mitigated/resolved). First line, always.
- **Impact:** blast radius (users, data, money, trust) and what is
  explicitly *not* affected, with evidence.
- **Timeline:** table — time | event | source (detection,
  mitigation, resolution).
- **Cause:** proved root cause, or leading hypothesis labelled as
  such plus what would prove it.
- **Fix and verification:** change made; regression test/check
  failing before, passing after; checker ≠ builder.
- **Not yet known:** open questions, exposure not yet ruled out.
- **Risks:** recurrence paths, follow-up exposure.
- **Next:** owner, deadline, alert/test/design change catching this
  cause class next time; deploy/rollback gates named.

## Status update

Where work stands (daily/weekly, sprint, pilot); Report compressed.
Flat and negative results reported equally.

- **Headline result:** the number or outcome that matters most.
- **Progress:** table — item | before | after/state | source.
- **What drove it:** evidence-backed causes; guesses labelled.
- **What did not move:** flat or negative results, plainly.
- **Blocked / at risk:** blocker, owner, unblock condition.
- **Not measured:** instrumentation or coverage gaps.
- **Next:** continue, change, or stop — reason and date.

## Grilling round

Pressure-testing before committing. One round = frontier questions
with recommended answers; the human answers — the agent does not
answer its own questions and proceed. No build plan smuggled in.

- **Decision under test:** commitment being grilled, one line,
  irreversibility stated.
- **Frontier questions:** numbered; each with why it matters,
  recommended answer, evidence that would change it.
- **Kill criteria proposed:** condition, metric, review date that
  would stop this work.
- **Unknowns that block:** answers without which building must not start.
- **Next:** who answers, by when, branch outcomes (proceed / shrink
  to experiment / kill).

## Persona review

Distinct professional lenses on a pitch, plan, or decision (chain
17). Personas advise; the named owner decides. Archetypes only — no
real people, invented quotes, or endorsements.

- **Decision and owner:** what is reviewed, who decides.
- **Panel:** personas invoked and why these lenses cover the real risks.
- **Verdicts:** per persona — core question, verdict, evidence cited
  from the artefact, challenge, flip condition, blind spot.
- **Disagreements:** conflicts resolved by evidence hierarchy
  (measured behaviour > stated intent; primary documents >
  summaries; reconciled numbers > forecasts), not by vote.
- **Missing evidence:** demanded but absent; reported, never invented.
- **Owner's call:** accepted/rejected arguments and why.
- **Next:** change or proof to produce, owner, review trigger.

## Finance review

Cash, books, unit economics, forecast, governance (chain 15);
thinking-cfo plus finance-ca/cfa/cs lenses. Not a substitute for a
retained CA, licensed adviser, or practising CS where required — say
so when filings, audit, or investment decisions are in scope.

- **Cash verdict:** balance, runway on actual burn, default-alive or
  dead on stated assumptions. First, always.
- **Numbers:** table — metric | actual | prior/forecast | variance |
  source.
- **Unit economics:** CAC, LTV (basis stated), payback, gross and
  contribution margin; cohort-observed where possible.
- **Books and compliance:** reconciliation status, receivables/DSO,
  tax and filing status, governance records; gaps named.
- **Forecast and scenarios:** base/downside/upside, assumptions per
  scenario, sensitivity to variables that matter.
- **Not checked:** accounts, periods, filings outside scope.
- **Risks:** concentration, working-capital, covenant, compliance
  exposure, with triggers.
- **Next:** decisions/filings due, owners, dates, approval gates
  (spend, fundraising, filing).
