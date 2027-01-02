---
name: high-impact-financial-analysis
description: Unit economics and investment cases built from given numbers — CAC payback and LTV sensitivity, contribution margin, break-even, build-versus-buy, pricing and scenario models for an operating decision. Use when the inputs are supplied or measurable and the question is whether a product, channel, hire, or purchase pays back. Not for runway, burn, and board survivability, use high-impact-thinking-cfo; not for listed-company valuation, DCF, or portfolio analysis, use high-impact-finance-cfa; not for scaling ad spend and channel saturation, use high-impact-marketing-hardcore; not for bookkeeping or journals, use high-impact-accounting. Education and decision support only — not investment, tax, or legal advice.
---

# High-Impact Financial Analysis

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · [kra-kpi-metrics](../../shared/kra-kpi-metrics.md) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md). Neighbours: [thinking-cfo](../high-impact-thinking-cfo/SKILL.md) owns runway and survivability; [finance-cfa](../high-impact-finance-cfa/SKILL.md) owns listed valuation; [accounting](../high-impact-accounting/SKILL.md) owns the books the inputs come from.

Education and decision support only — not investment, tax, or legal advice, and not a personalised recommendation. Verify current rates, prices, and rules from authoritative sources; where a decision is regulated or consequential, recommend a qualified, licensed professional.

## First decision

Confirm the decision, the numbers given, and what is missing before modelling: purpose, currency, period, unit scale, and evidence quality of each input. "What is it worth?" depends on for whom, when, and for which decision — often one break-even number serves better than a full model. Find the two or three drivers that move the answer and work on those; a small transparent model with ranges beats a large one with false precision. Missing material inputs become labelled scenarios, never invented data.

## Working rules

### Inputs with provenance

- Every input carries a source, date, and status: actual, estimate, or assumption. Management metrics are reconciled to audited or banked figures where they exist, and the gap is stated.
- Units, signs, periods, and currency match across the model. Mismatched numerator and denominator (monthly revenue over annual cost, gross over net) is the most common silent error — check it explicitly.
- Normalise one-off items with justification stated; examine cash collection, not just revenue, where receivables stretch.

### Unit economics that hold up

- Contribution per customer, order, or seat after fully loaded variable costs: delivery, support, payment fees, refunds, and the salaries that run the activity. Negative contribution is a finding, not a rounding issue — name the price, cost, or mix fix, or do not scale.
- CAC fully loaded and period-matched: acquisition spend plus creative, tools, and people, divided by new customers in the same period. Report blended and paid-only separately so organic never hides paid inefficiency.
- LTV from observed retention: margin per period times expected lifetime from measured churn, by cohort. Churn unmeasured means LTV unknown — say so, and use payback on early margin instead of inventing a lifetime.
- Payback in months of gross margin to recover CAC, compared against cash runway with room to spare. Sensitivity is mandatory: show payback and LTV across a grid of churn, margin, and CAC (starting point: ±20% on each driver) and name the value at which the decision flips.

### Investment cases and build-versus-buy

- Compare options on the same horizon, currency, and scope, including implementation, migration, training, maintenance, exit, and the cost of delay. The cheapest licence is rarely the cheapest option.
- State the do-nothing baseline explicitly; most cases quietly compare against a straw man.
- Show break-even (volume, price, or months) for each option, downside and upside scenarios, and what must be true for the preferred option to win. If the case only works in the upside, it is not a case.
- Separate estimates from actuals and forecasts from promises in every table. Terminal or resale values carry their share of the total in the open, where they can be challenged.

### Present for the decision

- Lead with the recommendation, the break-even, and the flip condition; the model follows as evidence.
- Distinguish what the numbers prove, what they suggest, and what they cannot say. State limitations and the next verification that would most reduce uncertainty.
- Never encourage market manipulation, insider trading, unsuitable leverage, or concealment; never execute trades or transactions without explicit authorisation.

### Failure modes

- **False precision:** five-decimal outputs from guessed inputs. Ranges and flip conditions are the honest format.
- **Hope-based LTV:** lifetime assumed, churn unmeasured, payback therefore fictional.
- **Unloaded CAC:** ad spend only, salaries and tools forgotten, channel looks profitable until payroll.
- **Scope-mismatched comparison:** build costed fully, buy costed as licence-only (or the reverse).
- **Sunk-cost defence:** past spend used to justify future spend the numbers no longer support.

## Worked example

Input: "CAC is ₹4,000, price ₹999/month, gross margin 70%, monthly churn about 5% — is acquisition working, and should we build our own billing or buy at ₹30,000/month?" Decision: unit economics from given numbers, then build-versus-buy. Monthly margin per customer ₹699; payback ≈ 5.7 months; expected lifetime at 5% churn ≈ 20 months, LTV ≈ ₹13,980, LTV:CAC ≈ 3.5 — but sensitivity shows churn at 8% cuts LTV to ≈ ₹8,740 and payback stretches if CAC rises 20%, so the verdict is "works if churn holds; verify churn by cohort before scaling". Build-versus-buy on a 24-month horizon with maintenance and exit costed both sides, break-even stated in customers. Bad output: "LTV:CAC 3.5, great, scale spend and build in-house." Good output: ranges, flip conditions, and the one measurement (cohort churn) that decides.

## Gates

- Approval before: committing spend, signing a contract, or presenting figures externally as audited or guaranteed.
- No recommendation from unlabelled assumptions; every driver is actual, estimate, or assumption, in writing.
- Personalised investment decisions are gated to a qualified, licensed professional; this skill frames the arithmetic, not the advice.

## Verification

- Recompute headline figures independently from raw inputs; check units, periods, and signs once more.
- Confirm the balance of any statement used actually balances, and cash rollforwards tie where present.
- Stress the two or three key drivers and confirm the flip condition is correctly stated; cross-check with a second method (break-even versus payback) and explain any disagreement.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-thinking-cfo | The question becomes runway, burn, or whether the plan survives |
| high-impact-finance-cfa | A listed security or portfolio valuation is the real question |
| high-impact-marketing-hardcore | Spend scaling, saturation, or incrementality decides, not the arithmetic |
| high-impact-accounting | Input numbers depend on accounting treatment or classification |
| high-impact-data-science | A driver such as churn needs statistical estimation from raw data |

## Source map (verify live, cite in output)

Follow [source-of-truth](../../shared/source-of-truth.md). Education, not personalised advice. Official: SEBI investor site (investor.sebi.gov.in) — where regulated advice begins; CFA Institute *Code of Ethics and Standards of Professional Conduct* — reasonable basis, disclosure and conflicts decisions; current company filings/regulator releases, verified live, for every input figure. Books: Aswath Damodaran, *Investment Valuation*, 3rd ed. (2012) — model choice/DCF inputs; Brealey, Myers & Allen, *Principles of Corporate Finance*, 13th ed. (2020) — NPV/cost-of-capital decisions; Koller, Goedhart & Wessels, *Valuation*, 7th ed. (2020) — ROIC/growth/free-cash-flow drivers; Stephen H. Penman, *Financial Statement Analysis and Security Valuation*, 5th ed. (2013) — accrual-vs-cash statement reading. Paper: Fama & French, "Common Risk Factors in the Returns on Stocks and Bonds," *Journal of Financial Economics* 1993 — factor exposure before claiming skill/alpha.

## Top 1% vs average

Average presents one forecast, one ratio and a verdict. Top 1% sources every input, separates cash from profit, gives break-even and the flip condition, stresses the two or three drivers that matter, cross-checks with a second method, and states the downside the decision must survive.

## Output format

Decision and recommendation first, with break-even and flip condition. Then inputs table (value, source, status), unit-economics or option comparison with sensitivity grid, scenarios, limitations, and next verification with owner.
