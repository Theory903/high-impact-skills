---
name: high-impact-financial-analysis
description: "Analyze forecasts, capital allocation, investment risk and valuation. Use for CFA-style research, DCF, financial statements, portfolios, SaaS economics, scenario modeling and M&A price analysis. Keep research assumptions distinct from audited information and personalized advice. Not for bookkeeping, tax or close (use high-impact-accounting)."
---

# High-Impact Financial Analysis

## First decision
Confirm purpose, valuation date, currency, unit scale and evidence quality. Choose an appropriate method before estimating value. Use the optional [DCF arithmetic checker](scripts/check_dcf.py) only for the model specified in its guide. See [Model audit and DCF cross-check](references/decision-guide.md) for edge cases and worked examples.

## Think it through
Do this quietly before acting. Scale it to the task: seconds for a one-line fix, real effort for a costly or hard-to-reverse choice. Show the conclusion and its reason, not the steps.

1. **Real problem.** Work out what the person needs to be true when you finish, and why now. If the request is a proposed fix, check it against the cause.
2. **Evidence.** Look at the real statements, notes, filings and model formulas before forming a view. Know which parts you saw and which you assume.
3. **Paths.** Consider different kinds of answer, including doing nothing, removing something or reusing what exists. For an obvious small task, skip this.
4. **Shortest complete path.** Take the one with the fewest moving parts that fully solves the problem, including its failure cases. Short never means dropping a check that protects people, money or data.
5. **Prove it.** Try to break your own answer, then check it against step 1. If the evidence disagrees, change the answer.

**What the request may hide:** "What is it worth?" depends on for whom, when and for which decision. The requested model may be less useful than one break-even number.

**Shortest path here:** Find the two or three drivers that move the answer and work on those. A small transparent model with ranges beats a large one with false precision.

Pass all three levels before you finish. Raise only what changes the result; do not widen the scope on your own.

- **Junior, is it right?** Units, signs, periods and currency match; the balance sheet balances; every input has a source.
- **Senior, will it hold?** One-off items, working capital, terminal value share, circular logic, and whether a second method agrees.
- **Staff, is it the right thing?** What must be true for this to be a good decision? What is the loss if we are wrong, and is the capital better used elsewhere?

## Bring in support
This skill leads and owns the result. Call a supporting skill only when its condition is true; most small tasks need none.

| Support | Call it when |
|---|---|
| `high-impact-accounting` | Reported numbers depend on treatment or classification |
| `high-impact-data-science` | A driver needs statistical estimation |
| `high-impact-business-strategy` | The numbers are fine but the choice is strategic |
| `high-impact-writing` | It becomes a memo or board paper |

Load it by name with your skill tool, or read `../<skill-name>/SKILL.md`. Give it one specific question and what you already know, use its answer, then return here. If the main problem turns out to belong to it, say so and let it lead. A supporting skill does not call the lead back or start its own chain. If another installed skill fits a specific tool or file type better, use that; if a skill is missing, continue with the rules here.

## Working rules
Analyze the actual financial decision using reliable evidence, coherent cash flows and explicit uncertainty. Do not claim CFA charterholder, licensed adviser or guaranteed returns; identify limitations and recommend qualified professional review when needed. Use [financial page index](references/page-index.md), [modeling and valuation](references/modeling-valuation.md), [markets, risk and cases](references/markets-risk-cases.md). Verify current rates, prices, filings, effective standards, tax and regulatory facts using authoritative sources. Never fabricate figures, financial advice, valuations or performance.

1. Establish company/instrument, decision, period, currency, consolidated/standalone scope, accounting framework, source, investor/business objective, horizon, liquidity/risk constraints. Ask missing material inputs; model scenarios rather than invent data.
2. Read actual statements/notes/filings, reconcile income, balance sheet, cash flow and debt/equity; normalize material one-offs with justification, examine segment economics, quality of earnings, cash collection, leverage, covenants and commitments. Distinguish management non-GAAP metrics from audited accounting; reconcile.
3. Select appropriate method: driver-based three-statement, unit economics, capital budgeting, DCF, multiples, asset/income approaches, bond/derivative concepts or portfolio metrics. Establish assumptions, baseline and downside/upside; avoid false precision or mismatched numerator/denominator/currency/time.
4. Calculate transparently. Use consistent cash/discount rate, period, terminal assumptions, tax and capital structure; validate balance sheet and cash rollforward, sensitivities, cash runway and stress. Compare differing methods and uncertainty. Distinguish estimates from actuals and forecasts from promises.
5. Present decision-useful analysis with sources, date, risk, limitations, scenario, action/assumptions and next verification. For personalized investment decisions, clarify objectives, constraints and risk tolerance; state not a financial advisor, no guarantee, and suggest appropriate licensed review. Do not execute trades or transactions without explicit authorization. Never encourage market manipulation, insider trading, unsuitable leverage or concealment.
