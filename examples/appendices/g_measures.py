"""Appendix G: business measures on small illustrative numbers (not HarborPoint data).

Each measure follows the data dictionary's definition. The numbers are small enough to
check by hand, which is the point: verify the arithmetic before trusting the code.
"""

import pandas as pd

lines = pd.DataFrame(
    {
        "transaction": ["T1", "T1", "T2", "T3"],
        "quantity": [2, 1, 4, 1],
        "unit_price": [50.0, 20.0, 10.0, 200.0],
        "unit_cost": [20.0, 12.0, 4.0, 150.0],
        "discount": [10.0, 0.0, 0.0, 0.0],
        "returned": [False, False, False, True],
    }
)
gross_line = lines["quantity"] * lines["unit_price"]
after_discount = gross_line - lines["discount"]
kept = ~lines["returned"]

gross_sales = gross_line.sum()
discounts = lines["discount"].sum()
returns = after_discount[lines["returned"]].sum()
net_sales = gross_sales - discounts - returns
cogs = (lines["quantity"] * lines["unit_cost"])[kept].sum()
gross_profit = net_sales - cogs
transactions = lines["transaction"].nunique()

print(f"Gross sales {gross_sales:.2f} - discounts {discounts:.2f}", end="")
print(f" - returns {returns:.2f} = net sales {net_sales:.2f}")
print(f"COGS {cogs:.2f} | gross profit {gross_profit:.2f}")
print(f"Gross margin (ratio of sums): {gross_profit / net_sales:.1%}")

line_net = after_discount[kept]
line_margin = (line_net - (lines["quantity"] * lines["unit_cost"])[kept]) / line_net
print(f"Average of line margins (wrong): {line_margin.mean():.1%}")
atv = net_sales / transactions
print(f"Average transaction value: {atv:.2f}", end="")
print(f" ({net_sales:.2f} / {transactions}, T3 included)")

# Marketing: rates and costs, each with its own denominator
impressions, clicks, conversions, spend, revenue = 20_000, 400, 20, 300.0, 1_200.0
print(f"CTR {clicks / impressions:.1%} | conversion {conversions / clicks:.1%}", end="")
print(f" | CPC {spend / clicks:.2f} | CPA {spend / conversions:.2f}", end="")
print(f" | ROAS {revenue / spend:.1f}")

# Change: percentage change for amounts, percentage points for rates
prior_sales, current_sales = 80_000.0, 92_000.0
prior_rate, current_rate = 0.90, 0.93
print(f"Sales change: {(current_sales - prior_sales) / prior_sales:.1%}")
print(f"On-time rate change: {(current_rate - prior_rate) * 100:.1f} points", end="")
print(f" (as a percentage change, {(current_rate - prior_rate) / prior_rate:.1%})")

# Budget variance for an expense: positive means over budget
budget, actual = 50.0, 54.0
variance = actual - budget
print(f"Expense variance: {variance:+.1f} thousand ({variance / budget:+.1%})")
