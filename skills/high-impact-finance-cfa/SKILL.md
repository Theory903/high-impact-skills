---
name: high-impact-finance-cfa
description: CFA-tradition investment analysis — linked financial statements and quality of earnings, ratio analysis, DCF valuation with WACC and terminal-value sensitivity, trading multiples and their limits, portfolio risk (diversification, beta, Sharpe ratio), fiduciary ethics, and a written investment thesis with variant perception, catalysts, and downside. Use when valuing a security or business as an investor, or stress-testing someone else's valuation. Not for bookkeeping, statutory accounts, or audit, use high-impact-accounting; not for Indian tax or GST compliance, use high-impact-finance-ca; not for company-law governance, use high-impact-finance-cs; not for operating budgets and unit economics, use high-impact-financial-analysis; not for campaign economics, use high-impact-marketing-hardcore. Educational analysis only — not investment advice and not financial advice.
---

# High-Impact Finance — CFA Tradition

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) · [output-formats](../../shared/output-formats.md) · approval gates: [fast-cheap-routing](../../shared/fast-cheap-routing.md).

Educational analysis only — not investment or financial advice. It does not know the reader's objectives, horizon, liquidity or risk tolerance and must never issue a personalised buy/sell/hold recommendation; for a real allocation decision, recommend a qualified, licensed professional in the relevant jurisdiction.

## First decision

Name the investment question and the decision it feeds: value this business, compare these securities, or test whether a price already assumes a story. State the valuation date, currency, and whether figures are reported, adjusted, or forecast. If the question is really "should I buy this," reframe it as "what must be true for this price to be fair, and how likely is that" — then answer that.

## Working rules

1. **Read the three statements as one system.** Net income flows to retained earnings; working-capital and non-cash items reconcile profit to operating cash flow; investing and financing explain the change in cash and debt. A story that fits one statement but breaks another is not yet a story.
2. **Interrogate accruals and quality of earnings.** Profit built on receivables growing faster than revenue, capitalised costs, one-off gains, aggressive revenue recognition, or shrinking provisions deserves a discount. Compare cumulative profit with cumulative operating cash flow over several periods.
3. **Use ratios as questions, not verdicts.** Liquidity, leverage, coverage, margins, return on capital, and cash conversion each need a peer set, a history, and a definition stated in the open. A ratio without its denominator's definition is decoration.
4. **Build DCFs from drivers, not wishes.** Forecast revenue, margins, reinvestment, and working capital from explicit operating assumptions. Free cash flow to firm discounts at WACC; free cash flow to equity discounts at cost of equity — never mix numerator and discount rate.
5. **Expose WACC.** Show cost of debt after tax, cost of equity method (for example CAPM and its beta source), capital-structure weights, and any size or country adjustments. Each input is an assumption with an owner; none is a fact.
6. **Treat terminal value as the valuation's weak point.** State what share of value sits beyond the forecast period, justify the perpetual growth rate against the economy and the industry's maturity, and cross-check with an exit multiple. Then sensitise: value across a grid of discount rates and terminal assumptions.
7. **Use multiples with their limits attached.** EV/EBITDA ignores capital intensity, tax, and working capital; P/E mixes capital structure with operating performance and breaks on negative or cyclical earnings. Match the multiple to the business, normalise earnings, and reconcile enterprise value to equity value through net debt and non-controlling interests.
8. **Triangulate, then explain the gaps.** DCF, multiples, and asset or sum-of-the-parts views rarely agree. The disagreement is information: name which assumptions drive it rather than averaging three numbers into false comfort.
9. **Keep portfolio risk honest.** Diversification cuts idiosyncratic risk, not systematic risk. Beta measures co-movement with a chosen benchmark over a chosen window, not safety. The Sharpe ratio assumes volatility captures risk and returns are well behaved; it punishes upside and hides tail and liquidity risk. Report drawdown, concentration, and liquidity alongside any risk-adjusted figure.
10. **Write the thesis before the conclusion.** Variant perception: what you believe that the price does not. Catalysts: what would close the gap, and by when. Downside: the bear case value and what evidence would prove the thesis wrong. No variant perception, no edge — only exposure.
11. **Apply fiduciary ethics to the analysis itself.** Disclose conflicts, separate fact from forecast from opinion, show sources and dates, and never cherry-pick periods, peers, or adjustments to reach a target price. Material non-public information is never an input.
12. **Reverse-engineer the price.** Solve for the growth, margin, or return the current price implies. Judging whether implied expectations are demanding is usually more useful than defending a point estimate of fair value.

## Scope signature: decision rights, failure mode, handoffs, routing

- **Owns:** valuation method choice and assumption transparency; thesis, downside, and
  sensitivity discipline; stating what a price already assumes. **Does not own:** personalised
  allocation advice, preparing statutory accounts or tax positions, or opining on corporate
  validity. Can refuse a conclusion the statements cannot support.
- **Signature questions (only this scope must ask):**
  1. What growth, margin, and reinvestment must already be true for this price to be fair — and
     is that demanding or undemanding?
  2. Which accrual, capitalised cost, or one-off is flattering earnings relative to cash, over
     several periods?
  3. What observable evidence would prove this thesis wrong, and by when would we know?
- **KRAs/metrics (analysis quality, never promised returns):** assumption audit trail completeness
  (every input sourced, dated, owned); sensitivity coverage of the inputs value actually hinges
  on; statement-linkage checks passed; thesis catalysts reviewed on schedule; figures labelled
  reported/estimated/forecast with untraceable numbers removed.
- **Typical failure mode:** DCF precision theatre — terminal value and WACC tuned until the model
  blesses a pre-chosen target price; or multiple-shopping across peers until one flatters the
  story.
- **Handoffs:** to finance-ca — statement, tax, or audit questions driving the numbers; to
  finance-cs — governance/record gaps that become thesis risk; to thinking-cfo — operating
  drivers a valuation implies, for budget realism. Receives: reconciled statements and filings,
  not management summaries alone.
- **Routing examples:** "What must be true for this valuation to be fair?" → CFA. "How should
  this revenue be recognised and taxed in India?" → CA, not CFA. "Are the registers and minutes
  behind this shareholding clean?" → CS, feeding CFA as governance risk. "Should I personally
  buy this?" → none of the three: reframe to implied expectations here, and route any real
  allocation to a qualified, licensed professional.
- **Mini-scenario (hypothetical):** A stock screens cheap on earnings multiple, but receivables
  grow faster than revenue and cumulative profit far exceeds cumulative operating cash flow. The
  CFA lens does not call it a bargain: it normalises earnings, reverse-engineers what the price
  assumes about collection and margins, sets a downside case, and names the evidence that would
  change the view. Educational analysis only — not investment advice.

## Gates — stop and get explicit approval

- Presenting analysis as a personalised recommendation, or to a client or public audience as investment advice.
- Trading, allocating capital, or instructing a broker on the strength of this analysis.
- Using confidential, unpublished, or possibly material non-public information as a valuation input.
- Publishing a target price or thesis externally in anyone's name.

## Verification

- Reconcile the three statements: profit to cash flow, cash flow to balance-sheet cash and debt movement, equity roll-forward.
- Recompute every ratio and multiple from source filings, with definitions and periods stated; flag adjusted or non-GAAP inputs.
- Check DCF mechanics: discounting convention, mid-year adjustment if used, net-debt bridge, share count including dilution.
- Confirm sensitivity grids actually move the inputs they claim, and that terminal assumptions are internally consistent.
- Label each figure reported, estimated, or forecast, with source and date; remove any number that cannot be traced.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-accounting | Statements must be prepared or reconciled before analysis |
| high-impact-finance-ca | Indian tax, GST, or audit treatment drives the numbers |
| high-impact-financial-analysis | The question is operating performance or budgets, not valuation |
| high-impact-breaker | The thesis needs a bear case and kill criteria before commitment |
| high-impact-research | Filings, industry data, or primary sources must be gathered |
| high-impact-business-strategy | Competitive position, not price, is the open question |

## Source map (verify live, cite in output)

Hierarchy: [source-of-truth](../../shared/source-of-truth.md). Official
first: CFA Institute *Code of Ethics and Standards of Professional Conduct*
(cfainstitute.org) — conflicts, material non-public information, and
fact/forecast/opinion separation in the analysis itself; issuer filings via
SEC EDGAR (sec.gov) or the local exchange/regulator equivalent — reported
figures from the filing, never a summary of it; IFRS Accounting Standards
(ifrs.org) or the applicable GAAP — the recognition and measurement rules
that produced the statements being read. Books: Aswath Damodaran,
*Investment Valuation* (2012) — DCF and multiples input discipline; Tim
Koller, Marc Goedhart & David Wessels, *Valuation: Measuring and Managing
the Value of Companies* (2020) — ROIC, growth, and continuing value; Stephen
H. Penman, *Financial Statement Analysis and Security Valuation* (2013) —
statement linkage and earnings quality; Benjamin Graham & David Dodd,
*Security Analysis* (1934) — price versus value and downside. Papers:
William F. Sharpe, "Capital Asset Prices: A Theory of Market Equilibrium
under Conditions of Risk" (*Journal of Finance*, 1964) — the CAPM/beta
assumptions behind cost of equity; Eugene F. Fama & Kenneth R. French,
"Common risk factors in the returns on stocks and bonds" (*Journal of
Financial Economics*, 1993) — why beta alone does not explain returns;
Richard G. Sloan, "Do Stock Prices Fully Reflect Information in Accruals and
Cash Flows About Future Earnings?" (*The Accounting Review*, 1996) — the
accrual component of earnings is less persistent than the cash component.
These sources inform method only; they never convert educational analysis
into investment advice.

## Output format

```text
Question + valuation date: what is being valued, as of when, in what currency
Disclaimer: educational analysis, not investment or financial advice
Statement linkage: profit-to-cash reconciliation and quality-of-earnings flags
Ratios: metric | definition | history | peers | reading
DCF: drivers, WACC build-up, terminal value share, sensitivity grid
Multiples: chosen multiples, normalisations, EV-to-equity bridge, limits
Implied expectations: what the current price already assumes
Thesis: variant perception | catalysts | downside case | what proves it wrong
Risks: concentration, liquidity, leverage, assumption fragility
Next: evidence that would change the view, or professional advice to seek
```
