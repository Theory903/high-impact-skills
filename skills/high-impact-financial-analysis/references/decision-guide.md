# Model audit and DCF cross-check

## FIN-A · Build a checkable model
Separate source notes, historical financials, assumptions, schedules, outputs and checks. For each period verify assets less liabilities and equity equals zero, cash changes agree with the cash flow statement, and debt and retained earnings roll forward. Reconcile new borrowing, principal paid, noncash changes and foreign exchange. Resolve differences at source rather than plugging cash. Distinguish a signed contract, recurring run rate, earned revenue and collections. Compare to [a public three-statement modeling workflow](https://github.com/anthropics/financial-services/blob/main/plugins/agent-plugins/pitch-agent/skills/3-statement-model/SKILL.md) for audit structure.

## FIN-B · Optional deterministic check
For end-of-year annual free cash flows to the firm, constant WACC and a stable perpetuity with a positive normalized final cash flow, pass JSON on standard input to python3 <skill-directory>/scripts/check_dcf.py. Use decimal rates, a common currency and consistent scale. Example data are synthetic.

```json
{"base":{"fcff":[100,100],"wacc":0.10,"growth":0,"debt":200,"excess_cash":50},"stress":{"fcff":[100,100],"wacc":0.125,"growth":0,"debt":200,"excess_cash":50}}
```

The first case produces enterprise value 1,000 and equity before other claims 850. Stress produces 800 and 650. About 82.6% of base enterprise value comes from the discounted terminal value. Show how it changes under defensible paired growth and discount assumptions. Reconcile minority interests, leases, preferred claims and other assets separately where applicable.

## FIN-C · Reject a misleading result
Do not use this checker for equity cash flows, banks requiring capital-based modeling, variable discount rates, midyear timing or unstable terminal margins. It tests arithmetic only. If source cash flows or risk assumptions are missing, give the missing-input schedule and scenario sensitivities and withhold a company-specific price. Identify the strongest counter-thesis and what evidence would change the decision.
