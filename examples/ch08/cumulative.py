"""How concentrated is gross profit? Cumulative shares of products, largest first."""

from sales_lines import sales_lines

lines = sales_lines()
costed = lines[lines["unit_cost"].notna()]  # P058 has no cost, so no gross profit
profit = costed.groupby("product_name")["gross_profit"].sum()
profit = profit.sort_values(ascending=False)
share = profit / profit.sum()
cumulative = share.cumsum()

print(f"Products: {len(profit)}")
print("Top five products and the running share of gross profit:")
print(cumulative.head(5).round(3).to_string())
for target in (0.5, 0.8):
    print(f"Products needed for {target:.0%} of gross profit: "
          f"{(cumulative < target).sum() + 1}")  # fmt: skip
