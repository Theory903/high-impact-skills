# Financial statement analysis, modeling and valuation

## Statement model

Start with period, currency, reporting framework, source/notes, consolidated scope, historical actuals and normalizations. Revenue driver = volume × realized price by product/cohort/segment (adjust gross/net, refunds/recognition); costs by fixed/variable, payroll, COGS, capex, depreciation, debt, tax and working capital. Link P&L, BS and CF; BS assets = liabilities + equity; beginning cash + CFO + CFI + CFF + applicable FX = ending cash; retained earnings rollforward; debt and PP&E schedules reconcile. Separate accounting profit, EBITDA, operating cash and free cash; no hardcoded outputs or unexplained plug. Scenario input → transparent formulas → output, actual/forecast labeled, checks for balance, totals/units and extreme inputs. Budget vs actual variance (price/volume/mix and cost), use evidence not retrospective assumption.

| Metric | Formula / interpretation | Limit |
|---|---|---|
| gross margin | (net sales − COGS)/net sales | definition per framework/product |
| current ratio | current assets/current liabilities | liquidity timing/quality matters |
| ROE | net income / average equity | leverage and negative equity distort |
| ROIC | NOPAT / defined average invested capital | consistently define operating assets/tax |
| DuPont ROE | margin × asset turnover × equity multiplier (compatible period/scope) | denominator consistency |
| DSO | average AR / relevant credit sales × days | seasonality/cash vs revenue |
| DIO | average inventory / COGS × days | business model |
| DPO | average AP / relevant purchases or explicitly proxy COGS × days | supplier terms and proxy |
| CCC | DSO + DIO − DPO | cash timing only, not profit |
| SaaS NRR | (starting period cohort recurring revenue + expansion − contraction − churn) / starting revenue | exclude new customers, define FX/time |
| GRR | starting less churn/contraction divided by starting | no expansion |
| Contribution | incremental net revenue − incremental variable cost | separate fixed/capex/working capital |
| CAC / LTV | scoped acquisition cost/new customers; discounted or defined expected cohort gross contribution | no simplistic ratio if sparse data |
| Payback / runway | actual cumulative contribution recovers CAC; forecast cash until minimum liquidity threshold | don't assume constant burn if variable |
| Break-even | fixed costs / positive contribution per unit | capacity/mix/step costs |

## Valuation and capital decisions

Time value: PV = CF_t/(1+r)^t; NPV = sum discounted incremental cash flows incl initial outlay; IRR is a rate solving NPV=0, may be multiple/nonexistent; compare NPV, risk and capital constraints for mutually exclusive investments. FCFF = EBIT×(1−applicable tax rate) + D&A − capex − increase operating NWC (adjustments as appropriate). Discount FCFF by consistent WACC; terminal Gordon growth assumes sustainable g < WACC and consistent economics; bracket against exit multiple where relevant. WACC = market-value equity/debt weights × appropriate required costs, debt tax shield only if usable; CAPM inputs market/period/currency-specific. FCFE discounted at cost of equity, not WACC. Separate enterprise value to equity bridge (cash/non-operating assets, debt/debt-like claims, minority/preferred and other adjustments by methodology); diluted share count if per-share. Multiples compare comparable business growth/margin/risk/accounting/period; EV multiples pair enterprise earnings; equity multiples pair equity earnings. Asset/NAV and sector-specific approaches when appropriate. Use sensitivity to driver, terminal growth and discount rate; disclose terminal contribution, leverage and uncertainty.

## Acquisition economics and pitch

Standalone target forecasts, buyer synergy scenario net of dis-synergies, one-time integration/tax/financing, capex/NWC, purchase price, net debt/debt-like/working capital adjustment, financing mix and covenants, dilution and post-close liquidity. Accretion in EPS is not proof of value creation. Compare return vs opportunity cost and downside; stress delay, lost customers, regulatory remedies and execution. Distinguish indicative valuation from actual signed terms and applicable purchase accounting. Diligence QoE, revenue concentration, recurring vs nonrecurring, AR collections, capitalization/leases/contingencies, liabilities, related parties and audit evidence. Investor research memo: thesis, source and as-of, business/industry, statements/quality, valuation scenarios, risk/counter-thesis, catalysts if evidenced, assumptions and limitations. Pitch must never claim guaranteed returns or misrepresent affiliation.

For subscription businesses, MRR is normalized monthly recurring contract revenue under a disclosed definition, ARR its annualized equivalent; neither automatically equals recognized accounting revenue, billings or cash collected. Reconcile movement through new, expansion, contraction, churn and reactivation against the contract cohort. Before formal valuation in India, distinguish an indicative analytical model from a regulated valuation engagement; confirm purpose/date, applicable law and any registered-valuer or other qualification requirement with the appropriate authority.
