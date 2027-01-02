---
name: high-impact-marketing
description: Campaigns, messaging, and funnel-entry diagnosis — who should care, why now, what offer/message/channel, and where buyers actually stop (e.g. signup conversion dropping). Use for campaign plans, launch messaging, headline/copy direction, and publish/spend approval gates; campaign headline/copy leads here with high-impact-writing in support. Not for funnel maths, CAC/LTV/payback, incrementality, or ad KILL thresholds at scale, use high-impact-marketing-hardcore; not for ICP, motion, or pricing/packaging design, use high-impact-gtm; not for first-customer channel sequencing, use high-impact-distribution; not for search-demand harvesting, use high-impact-seo.
---

# High-Impact Marketing

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) ·
[output-formats](../../shared/output-formats.md) ·
[anti-rework](../../shared/anti-rework.md) (standing gate) · approval gates:
[fast-cheap-routing](../../shared/fast-cheap-routing.md). Neighbours:
[marketing-hardcore](../high-impact-marketing-hardcore/SKILL.md) ·
[gtm](../high-impact-gtm/SKILL.md) ·
[distribution](../high-impact-distribution/SKILL.md) ·
[seo](../high-impact-seo/SKILL.md) · [writing](../high-impact-writing/SKILL.md).

## First decision

Name the buyer, the decision they must make, the channel, and the intended
behaviour. "We need more leads" may be positioning, price, product, or
follow-up — find the step where buyers actually stop before buying traffic.
Fix the leakiest step for the best customer first; test one message on one
channel with a clear stop point. Distinguish reported attribution from
incremental effect from the start.

## Working rules

### 1. Frame with baselines

- Business model, product, buyer/user, ICP (from gtm; if none exists, that
  gap is stated, not papered over), region, channel, baseline funnel numbers,
  goal, budget, time, sales capacity, legal/privacy constraints, evidence.
- Inspect artifacts (funnel data, customer words, spend, margin) before
  forming a view; make reversible assumptions explicit.

### 2. Research without inventing

- Customer interviews, behaviour/funnel data, search intent, competitive
  positioning, pricing, segmentation — triangulated with source, date,
  market, denominator, and limitations stated.
- Never invent competitor claims, search volumes, testimonials, or TAM. Use
  lawful public data and licensed tools; respect opt-outs and platform terms.

### 3. Position and message

- Segmentation → target → value proposition, differentiation against the
  real alternative (including no purchase), proof, brand voice. Message must
  make some buyers self-select out; copy any competitor could run fails.
- Campaign headline/copy is led here — audience, offer, claim, proof, call
  to action decided in this skill; writing supports on craft. Every claim
  true and evidenced; no false urgency, fabricated endorsements,
  discriminatory targeting, or hidden fees.
- Validate the message before scaling spend: small test, real buyers,
  stop/scale thresholds agreed in advance (starting points, tuned per
  channel economics with marketing-hardcore when spend scales).

### 4. Diagnose the funnel entry before adding volume

- For a drop (e.g. signup conversion falling): segment by source, device,
  cohort, and step; check instrumentation and recent changes (page, price,
  form, tracking) before theorising about demand. Compare like-for-like
  periods; a mix shift is not a conversion problem.
- One meaningful funnel with fixed definitions: visitor → signup →
  activated → paying, denominators stated. Diagnose the exact step, then
  fix that step; more traffic into a leaking step is rented waste.
- Lead quality and sales capacity count: a campaign that floods sales with
  unqualified leads has negative value however good the click rate looks.

### 5. Plan the campaign as a hypothesis

- Hypothesis, audience, offer, creative, landing page, budget, tracking
  plan, ownership, schedule, stop/scale thresholds. One variable changed per
  test where feasible; results read for the real objection, not just the rate.
- Channel choice follows where the buyer already pays attention and what the
  margin can bear — first-customer channel *sequencing* belongs to
  distribution, ICP/motion/pricing to gtm; this skill executes campaigns
  inside those decisions and flags when they are missing.

### 6. Execute, measure, improve — behind gates

- Verify the actual campaign/CRM instrument, attribution window, data
  lineage, conversion quality, lift versus correlation, retention. Holdouts
  or experiments where feasible.
- **Publish/spend gates are permanent:** never publish, send, or spend
  without explicit human approval of the exact asset, audience, budget cap,
  and stop condition. Never auto-spend, never let a platform "optimise"
  budget beyond the approved cap, never scale a test without a fresh
  approval. Drafts, plans, and recommendations are always allowed; live
  money and public claims are gated every time.
- Do not claim conversion, ROI, or campaign completion from mockups or
  platform-reported attribution alone. Document decision, evidence, risks,
  and next action after each test.

### Failure modes

- Buying traffic before diagnosing the leak; volume masking a broken step.
- Attribution reported as incrementality; platform numbers believed because
  they are flattering.
- Message validated on colleagues/followers instead of buyers; claims
  outrunning proof.
- Spend scaled on a winning test without fresh approval or a stop condition
  — the gate failure this skill exists to prevent.

## Worked example

Input: "Signup conversion dropped from 4% to 2.5% this month; should we run
ads to compensate?" Decision path: segment by source/device/step; found
mobile share rose and a new form field added friction at step 2; desktop
conversion flat — mix shift plus friction, not demand collapse. Output
shape: diagnosis with segmented table, fix order (remove/optionalise field,
mobile form pass), retest window and recovery threshold (starting point:
return to ≥3.5% blended within two weeks), ads explicitly *not* recommended
until the step is fixed, publish/spend gate stated for any later test. Bad
version: launch ads to refill the funnel and report platform conversions.
Good version: leak found and fixed first, spend gated behind proof.

## Gates

- Approval before every publish, send, or spend — exact asset, audience,
  budget cap, duration, stop condition. No auto-spend, no auto-scale, ever.
- No public claim, testimonial, logo, or number without evidence and, where
  a customer is named, their explicit permission.
- No campaign without baseline, tracking plan, and stop/scale thresholds.

## Verification

- Audience, offer, message, action, tracking clear; every claim checked
  against evidence. Incremental effect separated from attribution; lead
  quality, payback direction, saturation, and sales capacity reviewed.
- Post-test: result versus hypothesis and thresholds, spend versus cap,
  decision (stop/iterate/scale-with-approval) recorded.

## Bring in support

| Support skill | Call it when |
|---|---|
| [high-impact-marketing-hardcore](../high-impact-marketing-hardcore/SKILL.md) | Funnel maths, CAC/LTV/payback, incrementality, KILL thresholds decide |
| [high-impact-gtm](../high-impact-gtm/SKILL.md) | ICP, motion, or pricing/packaging is undecided |
| [high-impact-distribution](../high-impact-distribution/SKILL.md) | First-customer channel order is the whole problem |
| [high-impact-writing](../high-impact-writing/SKILL.md) | Headline/copy craft inside a campaign this skill leads |
| [high-impact-seo](../high-impact-seo/SKILL.md) | The demand is search-led and harvestable |
| [high-impact-antialgorithm](../high-impact-antialgorithm/SKILL.md) | Message/hook is interchangeable with every competitor's |

## Source map (verify live, cite in output)

Follow [source-of-truth](../../shared/source-of-truth.md): this product's live funnel/cohort/creative evidence > research below > platform benchmarks/creator claims; category transfer is an assumption — label it. Industry: Les Binet & Peter Field, *The Long and the Short of It* (IPA, 2013) — brand-building vs sales-activation balance + measurement horizons; databank is IPA effectiveness cases, not your category. Books: Byron Sharp, *How Brands Grow* (2010) — growth via penetration/mental+physical availability vs loyalty-deepening default; Robert B. Cialdini, *Influence* (1984) — persuasion mechanisms in message/offer, honesty/consent-gated, never dark patterns. Papers: Kevin Lane Keller, "Conceptualizing, Measuring, and Managing Customer-Based Brand Equity", *Journal of Marketing* (1993) — brand equity = awareness + associations, define before claiming to build it; Frank M. Bass, "A New Product Growth Model for Consumer Durables", *Management Science* (1969) — diffusion shape/why early extrapolation misleads, first purchases not repeat revenue. Cite the source actually used; re-verify claims live.

## Top 1% vs average

Average targets narrow "ideal" niche, optimises clicks weekly, calls it brand; top 1% builds reach/availability among light buyers, separates long vs short effects, judges each on its own horizon. Average message = feature list + superlatives; top 1% one memorable association tied to a buying situation, distinctive assets repeated unchanged long enough to compound. Average funnel drop = "more traffic"; top 1% diagnoses where buyers actually stop (offer/proof/friction/trust) before buying more entry.


## Output format

Buyer, decision, channel, intended behaviour first. Then diagnosis or
campaign hypothesis, baseline and segmented funnel evidence, message/offer/
proof, test plan with stop/scale thresholds, budget cap and publish/spend
gates pending approval, risks, owner, next step. Claims marked evidenced or
assumed.
