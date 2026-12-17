"""Four summaries that run without an error and give the wrong number."""

import pandas as pd

from sales_lines import sales_lines

lines = sales_lines()
net = lines["net_sales"].sum()

# 1. Distinct counts do not add across groups: one receipt can hold several categories.
by_category = lines.groupby("category")["transaction_id"].nunique()
print("1. Transactions, summed over categories:", by_category.sum(),
      "| in the file:", lines["transaction_id"].nunique())  # fmt: skip

# 2. pivot_table's default aggregation is the mean, not the sum.
default = pd.pivot_table(lines, values="net_sales", index="store_region")
print("2. Default pivot, East:", round(default.loc["East", "net_sales"], 2),
      "| East's net sales:",
      round(lines.loc[lines["store_region"] == "East", "net_sales"].sum(), 2))

# 3. groupby leaves out rows whose key is missing: here, every non-member line.
by_member = lines.groupby("customer_id")["net_sales"].sum()
print(f"3. Net sales summed over members: ${by_member.sum():,.2f} | file: ${net:,.2f}")

# 4. A margin whose numerator and denominator cover different lines.
mixed = lines["gross_profit"].sum() / net  # P058's net sales in the denominator only
print(f"4. Mixed margin: {mixed:.2%} | ratio over the same lines: "
      f"{lines['gross_profit'].sum() / lines['costed_net_sales'].sum():.2%}")
