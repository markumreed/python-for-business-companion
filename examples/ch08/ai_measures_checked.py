"""The assistant's numbers beside the dictionary's definitions."""

import pandas as pd

from sales_lines import sales_lines

lines = sales_lines()
lines["line_margin"] = lines["gross_profit"] / lines["net_sales"]  # 0/0 is NaN
groups = lines.groupby("category")
checked = pd.DataFrame({
    "mean_line_margin": groups["line_margin"].mean(),
    "gross_margin": groups["gross_profit"].sum() / groups["costed_net_sales"].sum(),
    "mean_per_line": groups["net_sales"].mean(),
    "atv": groups["net_sales"].sum() / groups["transaction_id"].nunique(),
})
print(checked.round(3).to_string())
print()
print("Lines whose margin is NaN and so left out of the mean:",
      lines["line_margin"].isna().sum())  # fmt: skip
print("Returned lines in the file:", lines["returned"].sum())
