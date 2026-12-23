"""Check end-of-year, constant-WACC, perpetuity-growth FCFF scenarios from JSON stdin."""
import json
import sys
from decimal import Decimal, DecimalException, localcontext


def number(value):
    if not isinstance(value, (Decimal, int)) or isinstance(value, bool):
        raise ValueError("Provide finite JSON numbers")
    amount = Decimal(value)
    if not amount.is_finite():
        raise ValueError("Nonfinite value")
    return amount


def calculate(row):
    fields = {"fcff", "wacc", "growth", "debt", "excess_cash"}
    if not isinstance(row, dict) or set(row) != fields:
        raise ValueError("Expected exactly " + ", ".join(sorted(fields)))
    if not isinstance(row["fcff"], list) or not row["fcff"]:
        raise ValueError("Supply at least one annual FCFF")
    flows = [number(x) for x in row["fcff"]]
    rate, growth, debt, cash = [number(row[k]) for k in ("wacc", "growth", "debt", "excess_cash")]
    if not (0 < rate < 1 and -1 < growth < rate):
        raise ValueError("Use decimal rates with 0 < WACC < 1 and -1 < growth < WACC")
    if min(debt, cash) < 0 or flows[-1] <= 0:
        raise ValueError("Require nonnegative debt and excess cash and a positive normalized final FCFF")
    with localcontext() as context:
        context.prec = 40
        explicit = sum(flow / (1 + rate) ** year for year, flow in enumerate(flows, 1))
        terminal = flows[-1] * (1 + growth) / (rate - growth) / (1 + rate) ** len(flows)
        enterprise = explicit + terminal
        result = {"pv_forecast": explicit, "pv_terminal": terminal,
                  "enterprise": enterprise, "equity_before_other_claims": enterprise - debt + cash}
        return {key: format(value, ".4f") for key, value in result.items()}


if __name__ == "__main__":
    try:
        scenarios = json.load(sys.stdin, parse_float=Decimal)
        if not isinstance(scenarios, dict) or not scenarios:
            raise ValueError("Supply a JSON object keyed by scenario")
        print(json.dumps({key: calculate(row) for key, row in scenarios.items()}, indent=2))
    except (ValueError, DecimalException) as error:
        sys.exit(f"Cannot calculate: {error}")
