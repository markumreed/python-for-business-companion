"""Rank the categories two ways: by what customers paid and by what HarborPoint kept."""

import pandas as pd

from sales_lines import sales_lines

lines = sales_lines()
totals = lines.groupby("category")[["net_sales", "gross_profit"]].sum()
ranks = pd.DataFrame({
    "rank_by_net": totals["net_sales"].rank(ascending=False).astype(int),
    "rank_by_profit": totals["gross_profit"].rank(ascending=False).astype(int),
    "share_of_net": totals["net_sales"] / totals["net_sales"].sum(),
    "share_of_profit": totals["gross_profit"] / totals["gross_profit"].sum(),
})
print(ranks.sort_values("rank_by_net").round(3).to_string())
more_sales = totals.loc["Small Appliances"] - totals.loc["Bedding & Bath"]
print()
print(f"Small Appliances sold ${more_sales['net_sales']:,.2f} more than Bedding & Bath")
print(f"and kept ${-more_sales['gross_profit']:,.2f} less gross profit.")
