---
name: high-impact-market-research
description: Market research for a build, enter, or pricing decision — bottom-up TAM/SAM/SOM from accounts times ACV, segmentation, competitor teardown, willingness-to-pay tests, and interview and survey bias control. Use when sizing a market, choosing a segment, or testing whether buyers will pay before committing. Not for general evidence gathering on any topic, use high-impact-research; not for diagnosing stated buyer objections in live deals, use high-impact-pattern-recognition; not for diagnosing stated buyer objections in live deals, use high-impact-pattern-recognition; not for positioning, messaging, or campaigns once the market is chosen, use high-impact-marketing; not for funnel economics at scale, use high-impact-marketing-hardcore.
---

# High-Impact Market Research

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md).

## First decision

Name the decision the research must settle — build or not, enter which segment, charge what — and the finding that would flip it. Size without a decision is trivia; a market can be enormous and still unreachable, unprofitable, or already owned. Write the kill criteria before collecting numbers, while you can still believe them.

## Working rules

1. **Build TAM bottom-up.** Count identifiable accounts that fit the buyer definition, multiply by a defensible annual contract value (ACV) or annual spend per account, and show both inputs with sources. Top-down figures (a percentage of a published industry total) are a sanity check only, never the headline: they hide who the buyer is and what they would actually pay.
2. **Define SAM and SOM as filters, not fractions.** SAM is the subset of TAM your product, geography, language, regulation, and channel can genuinely serve today. SOM is what you can realistically win in a stated period given sales capacity, competition, and switching costs. Each narrowing names the constraint that causes it; an unexplained percentage is a guess wearing arithmetic.
3. **Segment by behaviour, not demographics alone.** Useful segments differ in problem severity, current workaround, budget owner, buying trigger, and willingness to switch. A segment you cannot list, reach, or recognise in a sales call is a persona, not a market. Rank segments by pain times reachability, and research the top one deeply before broadening.
4. **Tear down competitors as a buyer sees them.** For each real alternative — including spreadsheets, agencies, internal tools, and doing nothing — record target segment, pricing and packaging, the job it wins on, where users complain, and switching cost. Use their pricing pages, docs, changelogs, and reviews as primary sources; date every observation, because pricing and positioning change without announcement.
5. **Separate stated from revealed preference.** What people say they would pay or use is weak evidence; what they already pay for, renew, queue for, or hack together is strong evidence. Weight past behaviour, current spend, and signed commitments above survey intent, and say which kind each claim rests on.
6. **Interview about the past, not your idea.** In the tradition popularised by The Mom Test, ask about specific recent behaviour — the last time the problem occurred, what they did, what it cost, who else was involved — and avoid pitching, leading questions, and asking whether they like a hypothetical product.
7. **Design surveys against bias.** Screen for the actual buyer, randomise option order where it matters, offer "none / other / don't know" exits, and never embed the desired answer in the question. Report sample size, recruitment source, and who is missing; a self-selected sample describes its respondents, not the market.
8. **Test willingness to pay with named methods and their limits.** Van Westendorp price-sensitivity questions map acceptable price ranges but measure stated perception, not purchase. Gabor-Granger ladders a price until refusal and estimates demand at each point, but anchors on the starting price and still lacks a real wallet. Treat both as range-finders to be confirmed by a priced pilot, deposit, or paid trial.
9. **Research pricing as value, not cost-plus.** Anchor on the economic value delivered or the cost of the current workaround, then check competitor price points and budget thresholds that trigger procurement review. Test the metric you charge on (seats, usage, outcomes) as carefully as the number; a wrong metric punishes your best customers for succeeding.
10. **Grade the evidence.** Label each load-bearing claim by strength: observed transactions or contracts, primary documents, structured interviews, surveys, secondary reports, or assumption. A sizing model is only as honest as its weakest input, so run sensitivity on account count and ACV and show the range, not a single confident figure.
11. **Hunt for disconfirmation.** Interview churned users of competitors, buyers who chose nothing, and segments you expect to reject you. If every conversation confirms the plan, the sample or the questions are filtering out the truth.
12. **End with a decision, not a deck.** Convert findings into enter / don't enter, segment choice, price range to test, and the cheapest next experiment that could still kill the idea.

## Gates — stop and get explicit approval

- Contacting interviewees, survey respondents, or competitors' customers in the user's or a client's name.
- Paying for market reports, panels, data, or participant incentives.
- Mystery-shopping competitors, creating fake accounts, or any misrepresentation to obtain pricing or access.
- Publishing market claims, or sending sizing figures to investors or clients as final.

## Verification

- Recompute TAM/SAM/SOM from the stated account counts and ACV; confirm each narrowing filter is named and sourced.
- Check every competitor claim against a dated primary page or document actually opened, not a summary of one.
- Confirm interview and survey instruments contain no leading or pitch-embedded questions, and that sample limits are stated.
- Mark each conclusion as observed, stated, secondary, or assumed; anything unmarkable gets cut or researched further.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-research | The question widens beyond markets to general evidence |
| high-impact-marketing | Findings must become positioning, messaging, or campaigns |
| high-impact-marketing-hardcore | Pricing meets funnel maths, CAC, and payback at scale |
| high-impact-grilling | The segment or problem definition itself may be wrong |
| high-impact-grounding | A finished sizing or pitch deck needs claims audited |

## Worked example (hypothetical)

Input: "The market is huge, so build for all freelancers." Decision: size bottom-up instead — reachable accounts in one segment times realistic ACV, with sources and a range — then test willingness to pay behaviourally with a paid pilot before treating survey enthusiasm as demand. Bad: cite a top-down headline number. Output shape: verdict with confidence, sizing inputs and range, ranked segments, competitor teardown including do-nothing, willingness-to-pay evidence, unknowns, cheapest killing experiment.

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md). Official/primary first: SEC EDGAR (sec.gov) — public-company filings as primary competitor/market evidence; competitors’ own dated pricing pages, docs and changelogs — teardown claims, opened and dated, never summaries. Books: Rob Fitzpatrick, *The Mom Test* (2013) — past-behaviour interview questions, commitment over compliments; Clayton M. Christensen, Taddy Hall, Karen Dillon & David S. Duncan, *Competing Against Luck* (2016) — Jobs to Be Done segmentation by progress/circumstance; Madhavan Ramanujam & Georg Tacke, *Monetizing Innovation* (2016) — willingness-to-pay and value-based packaging. Papers/methods: Peter van Westendorp, “NSS-Price Sensitivity Meter (PSM)” (ESOMAR Congress proceedings, 1976) — acceptable price range from stated perception only; André Gabor & Clive W. J. Granger, “Price as an indicator of quality: report on an enquiry” (*Economica*, 1966) — price-ladder/price-as-quality-signal lineage, not proof of demand.

## Output format

```text
Verdict: enter / don't enter / test further, with confidence
Decision + kill criteria: what this settles and what would flip it
Sizing: TAM/SAM/SOM as accounts x ACV, inputs sourced, range shown
Segments: ranked table — pain, workaround, budget owner, reachability
Competitors: teardown table incl. do-nothing, dated primary sources
Willingness to pay: method used, range found, limits, behavioural proof
Evidence grades: observed / stated / secondary / assumed per claim
Unknowns: missing buyers, untested prices, sample gaps
Next: cheapest experiment that could still kill the idea
```
