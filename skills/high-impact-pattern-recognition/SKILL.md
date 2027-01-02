---
name: high-impact-pattern-recognition
description: Human pattern-recognition index — build and use a named pattern library: signal vs noise, base rates before stories, pattern naming/indexing, pattern diary and review loop; read Instagram/Meta ads patterns (creative hooks, formats, audience signals, fatigue) ethically from your own accounts, public ad libraries and consented data only, never scraping or violating platform terms; read buyer/user/creator mindset from evidence, not projection. Use when spotting what repeats across customers, tickets, content, ads, bugs or decisions — including whether a repeated buyer objection (price) is the real blocker — and turning it into a reusable index. Not for current best-practice patterns from docs/papers, use high-impact-reference; not for causal claims from data, use high-impact-data-science-hardcore; not for copying a competitor's creative, learn the pattern, make your own.
---

# High-Impact Pattern Recognition

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) ·
[output-formats](../../shared/output-formats.md). Every pattern: named, counted, base-rated,
falsifiable — shapes in noise are not insight.

## First decision

Name the stream (customers, ads, content, bugs, decisions, markets), the decision the pattern would
change, observation window, and sample size — before any claim. No decision, no pattern-spotting.

## Pattern library method

1. **Collect instances, not impressions.** Log cases with date, context, outcome.
2. **Base rate first.** How often anyway? Matching the base rate predicts nothing. Count hits,
   misses, non-events.
3. **Signal vs noise.** Must survive repetition across independent cases, a mechanism, and a
   prediction about the next case; fail any one = hypothesis, label it.
4. **Name and index it.** Short name, one-line definition, signature/counter-signals, exceptions,
   last verified date.
5. **Predict, then review.** Write the prediction before the next instance; review weekly/monthly
   (confirmed/weakened/killed). Killed patterns stay, marked dead with killing evidence.
6. **Promote carefully.** Pattern → checklist → template → automation, only as evidence hardens.

## Pattern diary format

```text
Pattern: name | first seen | instances n= | base rate
Signature: signals that say it is present
Mechanism: why it would work, in one sentence
Prediction: what happens next if true
Counter-evidence: misses, exceptions, alternative explanation
Status: hypothesis / working / proven / dead | last reviewed
Decision it changes: what we do differently because of it
```

## Instagram / Meta ads pattern reading — ethical bounds

Sources only: own ad accounts/analytics, public ad libraries, normally viewable content, consented
data. Never scrape against terms, use fake accounts, collect personal data, or copy creative —
extract the pattern, produce original work.

Patterns worth indexing:

- **Hook patterns:** first-seconds promise, question, demo,
  before/after, founder face, pattern-interrupt. Log hook type
  against your own retention/CTR, not creator claims.
- **Format patterns:** UGC vs polished, carousel teaching vs
  single image, native captions, length vs completion.
- **Audience signals:** comment language (objections, price
  questions, use-case confessions) read in aggregate for mindset,
  never profiling individuals.
- **Fatigue patterns:** frequency up, CTR down, comments turning
  repetitive — refresh creative angle before raising budget;
  apply the KILL rule from distribution/marketing skills.
- **Funnel patterns:** which hook earns clicks that convert vs
  clicks that bounce; pattern is in the join, not the ad alone.

Claims need your numbers or labelled public evidence; creator-reported ROAS is marketing.

## Mindset reading — evidence, not projection

- **Buyer mindset:** job they hire the product for, feared
  outcome, status signal, switching cost. Evidence: their words
  in calls/reviews/support, search queries, churn reasons.
- **User mindset:** workflow reality, skill level, interruption
  cost, trust threshold. Evidence: observed behaviour, session
  data, FDE-style embedding — not survey intentions alone.
- **Creator mindset:** what the format rewards, audience they
  serve, monetisation pressure. Explains content shape; never
  excuse copying it.
- **Projection check:** "people like me would…" is n=1; test against a real counter-instance before
  it drives spend/build.
- Mindset models are lenses with expiry dates; re-verify when
  cohort, price or channel changes.

## Gates — stop and get explicit approval

- Any data collection beyond own accounts/public libraries/
  consented data. Scraping and term-violating automation: refused.
- Acting on a pattern with spend, pricing or client-facing
  changes before its prediction has survived review.
- Profiling or targeting individuals from pattern data.

## Verification

- Instances counted with base rate and misses included.
- Mechanism stated; alternative explanation considered.
- Prediction written before next instance; review date set.
- Ads/mindset claims sourced from own/public/consented evidence,
  labelled where illustrative.
- Index updated: new, strengthened, weakened or killed patterns.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-reference | Pattern should be checked against published best practice |
| high-impact-data-science-hardcore | Pattern implies a causal claim needing design/power |
| high-impact-marketing-hardcore | Ads pattern becomes budget/funnel economics |
| high-impact-templates | Proven pattern graduates into a template |
| high-impact-grounding | Pattern claims entering a report/pitch |

## Worked example (hypothetical)

Input: buyers keep saying "too expensive" in sales calls. Decision: log instances with date, context, and outcome; check the base rate of price objections in won deals too, then predict — if price is the real blocker, a smaller paid pilot converts; if not, objections move to timing. Bad: cut price on impression. Output shape: stream and decision, patterns with instance counts and base rates, mechanism, prediction, counter-evidence, index updates, review date.

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md). The pattern library is pack method: primary evidence is counted instances, misses and base rates in the user’s own stream plus dated predictions; external sources ground bias/forecasting/recognition, not any specific market pattern. Official/primary first: Meta Ad Library (facebook.com/ads/library) — ads actually running, advertiser/keyword search, dates/platforms/versions; it shows ads, not performance, so own-account analytics stay primary for fatigue/CTR/conversion patterns. Books: Daniel Kahneman, *Thinking, Fast and Slow* (2011) — base-rate neglect, representativeness, availability, anchoring; Philip E. Tetlock & Dan Gardner, *Superforecasting* (2015) — falsifiable predictions, calibration and updating/review loop; Gary Klein, *Sources of Power* (1998) — recognition-primed decision making and expert pattern recognition limits. Papers: Amos Tversky & Daniel Kahneman, “Judgment under Uncertainty: Heuristics and Biases” (*Science*, 1974) — predictable judgment errors; why base rates and misses must be counted.

## Output format

```text
Stream + decision: what was read, what it changes
Patterns found: name | n instances | base rate | signature | status
Signal check: mechanism, prediction, counter-evidence
Ads/mindset read: hook/format/fatigue or buyer/user/creator, sourced
Index updates: added / strengthened / weakened / killed
Next prediction + review date: falsifiable, dated
```
