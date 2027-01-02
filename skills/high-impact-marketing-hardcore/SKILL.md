---
name: high-impact-marketing-hardcore
description: Hardcore growth economics beyond positioning and campaigns — offer and ICP precision, funnel maths, CAC/LTV/payback with honest attribution, creative testing discipline, channel saturation and marginal CAC, incrementality tests, ethical pricing psychology, and retention/expansion economics. Use when scaling spend, judging whether growth is real, applying the ad KILL rule, or pricing and packaging an offer. Not for campaign execution, publishing, or budget-approval gates, use high-impact-marketing; not for first customers and channel sequencing, use high-impact-distribution; not for harvesting search demand, use high-impact-seo; not for basic positioning, messaging, or campaign drafting, use high-impact-marketing; not for social-ads account/campaign execution, use high-impact-social-ads.
---

# High-Impact Marketing Hardcore

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md).

## First decision

Decide which question the numbers must answer before touching a campaign: is the offer wanted (ICP + offer fit), is acquisition profitable (CAC vs LTV), or is reported growth real (incrementality)? Each needs different evidence. Scaling spend before the first two are answered only buys a larger, more expensive unknown.

## Working rules

1. **Sharpen the ICP until it excludes.** Name the segment, trigger event, budget owner, and disqualifiers. "SMBs" is not an ICP; a buyer you can list, reach, and recognise in a CRM is. A wider ICP usually lowers conversion faster than it adds reach.
2. **Sell an offer, not a product.** State outcome, timeframe, scope, price logic, and risk reversal in one breath. If the offer needs a paragraph of caveats to sound true, it is not ready to advertise.
3. **Do the funnel maths as a chain.** Write every step with its own conversion rate and denominator: impression → click → lead → qualified → opportunity → paid → retained. A blended rate hides which link is broken; fix the weakest link before buying traffic.
4. **Separate cohort from snapshot.** Snapshot conversion mixes new and old traffic and flatters or damns unfairly. Judge a change on the cohort exposed to it, over the same window, against a cohort that was not.
5. **Compute CAC fully loaded.** Ad spend plus creative, tools, agency, and the salaries that run acquisition, divided by new customers in the same period. Report blended and paid-only CAC separately; never let organic hide paid inefficiency.
6. **Compute LTV from retention, not hope.** LTV = margin per period × expected lifetime from observed churn, by cohort. If churn is unmeasured, LTV is unknown — say so, and use payback on first purchase margin instead of inventing a lifetime.
7. **Payback is the survival metric.** Months to recover CAC from gross margin must fit cash runway with room to spare.
8. **Attribute honestly.** Last-click over-credits closers; platform-reported conversions double-count. Reconcile platform numbers against CRM/billing truth, state the attribution window, and treat any single source as an upper bound.
9. **Test creative with discipline.** One variable per test, a hypothesis written before launch, and a sample size decided in advance from the baseline rate and smallest effect worth acting on. Peeking and stopping early manufactures false winners.
10. **Watch fatigue, not just CTR.** Rising frequency with falling conversion per impression means the audience is exhausted, not that the ad "stopped working". Refresh creative or widen the pool; do not just raise budget into the same faces.
11. **Price the marginal customer.** Average CAC can look healthy while the next increment of spend buys customers at a loss. Report marginal CAC per budget step; saturation is when marginal CAC crosses the payback ceiling, whatever the average says.
12. **Prove incrementality before scaling.** Holdouts, geo splits, or on/off tests answer "would these sales have happened anyway?" — the question dashboards cannot. Brand and retargeting spend especially must earn its budget this way.
13. **Use pricing psychology ethically.** Anchoring, tiering, and honest deadlines are fine; fake scarcity, invented strikethrough prices, hidden fees, and dark-pattern cancellation are not — they convert once and tax trust, refunds, and chargebacks after.
14. **Retention and expansion are the cheapest growth.** Model churn reduction and expansion revenue with the same rigour as acquisition; a point of churn often beats a point of conversion, and existing customers need no CAC at all.

## Gates — stop and get explicit approval

- Increasing spend, launching paid campaigns, or committing budget beyond the agreed test amount.
- Publishing ads, landing pages, pricing, or offers in public.
- Making performance, savings, or outcome claims in any copy — each claim needs evidence on file before it ships.
- Changing prices, tiers, or guarantee terms for existing customers.

## Verification

- Recompute CAC, LTV, and payback from raw spend and billing exports, not dashboard screenshots; show denominators and windows.
- Reconcile platform conversions to CRM/billing records and report the gap, not just the platform number.
- Confirm every test had its hypothesis, sample size, and stop rule written before results were read.
- Check marginal CAC at current spend, not only the blended average.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-distribution | Proof is missing and first customers, not scale, are the problem |
| high-impact-seo | The growth lever is existing search demand, not paid or offer economics |
| high-impact-marketing | Positioning, messaging, or campaign construction needs work first |
| high-impact-grounding | Claims in copy must be tied to evidence before publishing |
| high-impact-antialgorithm | Every ad and offer sounds like every competitor's |

## Worked example (hypothetical)

Input: CAC rose as ad spend doubled; founder wants to double again. Decision: compute marginal CAC, not blended, and payback on gross margin; if the next cohort pays back beyond runway, hold spend and run a holdout to test incrementality before scaling a possibly saturated channel. Bad: scale on platform-reported conversions. Output shape: scale/hold/cut/test decision, funnel rates with denominators, CAC and payback, attribution limits, saturation read, incrementality evidence, stop rule.

## Source map (verify live, cite in output)

Follow [source-of-truth](../../shared/source-of-truth.md): this business's
billing/CRM cohorts and holdout results > research below > platform-reported
conversions (vendor incentive labelled). Official/vendor: Meta and Google Ads
help for conversion-lift/incrementality experiment mechanics and eligibility —
volatile and self-interested, so mechanics only, never proof of effect. Books:
Ron Kohavi, Diane Tang and Ya Xu, *Trustworthy Online Controlled Experiments*
(2020) — experiment design, trustworthiness checks, peeking/novelty pitfalls;
Les Binet and Peter Field, *The Long and the Short of It* (IPA, 2013, also in
high-impact-marketing) — activation vs brand horizons so short-window ROAS is
not the whole verdict. Paper: Thomas Blake, Chris Nosko and Steven Tadelis,
"Consumer Heterogeneity and Paid Search Effectiveness", *Econometrica* (2015)
— field-experiment evidence that attributed paid-search returns can vastly
overstate incremental effect; transfer to other channels is an assumption.

## Top 1% vs average

Average scales on blended CAC and platform ROAS; top 1% prices the marginal
customer, proves incrementality with a holdout before scaling, and kills or
refreshes creative on pre-set rules. Average tests ten wordings of one angle;
top 1% tests distinct audience x angle cells and writes the winner/loser
comparison before spending more.

## Staff-level check: KILL rule and creative diversification

- [ ] Target cost per lead derived from pilot/offer economics before spend;
  hard cap and audit log set; no agent raises budgets (approval-gated).
- [ ] KILL applied mechanically *after its power floor*: expected leads
  λ = spend ÷ target cost per lead (CPL) pre-registered; zero leads does not
  pause an ad set until λ ≥ ~5 (starting point — see reel-refined rule), and
  2–3x target spend is a review trigger, not a kill. Breach of the
  pre-registered rule reported plainly, not explained away.
- [ ] Diversification is real: cells differ by audience and angle/hypothesis,
  not wording; frequency/fatigue read per cell, winners vs losers in writing.
- [ ] Marginal CAC at current spend vs payback ceiling; platform vs billing gap
  reconciled; incrementality measured or explicitly "not yet measured".
  Scaling with any box unchecked = buying a larger unknown.

## Output format

```text
Decision: scale / hold / cut / test — and what question it answers
ICP + offer: segment, trigger, outcome, price logic, risk reversal
Funnel: each step's rate and denominator, weakest link named
Economics: CAC (blended + paid), LTV basis, payback months, window
Attribution: source, window, platform-vs-billing gap
Saturation: marginal CAC at current spend vs payback ceiling
Incrementality: holdout/geo evidence, or "not yet measured"
Risks: what would make this growth illusory
Next: single test or spend change, owner, stop rule
```

## Reel-refined rules: KILL rule and creative diversification

- **Ad KILL rule (mechanical, power-floored):** predefine target cost per lead (CPL) before spend. Expected leads λ = spend ÷ target CPL. **Do not pause on zero leads until λ ≥ ~5** (labelled starting point, tuned to lead value and the cost of a false kill; pre-register a higher floor for high-value/low-volume offers). Why: under a Poisson approximation an on-target ad set shows zero leads with probability e^−λ — ~13.5% at λ=2 and ~5% at λ=3, so the old "pause at 2–3x target spend with zero leads" rule false-kills roughly 1 in 8 to 1 in 20 good ad sets; at λ=5 the false-kill chance is ~0.7%. Treat 2–3x target spend with zero leads as a review trigger (tracking, audience, landing, offer), not a pause. Once the floor is met, apply the pause mechanically — no "give it more time" without new evidence and approval. If leads arrive but CPL exceeds the agreed ceiling, judge at the pre-registered sample from rule 9, not by peeking. No agent raises budgets; spending stays approval-gated with hard caps and audit log.
- **Diversify angles, not wording.** Test audience × angle cells; ten variants of one message reach the same people faster. Compare winners vs losers in writing before scaling; cheap versioning comes after one proven message.
- Course/income maths without distribution proof is labelled claim, never forecast input.
