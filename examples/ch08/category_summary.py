"""One row per category: totals first, then the ratios computed from the totals."""

import pandas as pd

from sales_lines import sales_lines

pd.set_option("display.width", 88)
lines = sales_lines()
categories = lines.groupby("category").agg(
    lines=("line_id", "size"),
    transactions=("transaction_id", "nunique"),
    net_sales=("net_sales", "sum"),
    gross_profit=("gross_profit", "sum"),
    costed_net_sales=("costed_net_sales", "sum"),
)
categories["margin"] = categories["gross_profit"] / categories["costed_net_sales"]
categories["share"] = categories["net_sales"] / categories["net_sales"].sum()
categories = categories.sort_values("net_sales", ascending=False)

shown = ["lines", "transactions", "net_sales", "gross_profit", "margin", "share"]
print(categories[shown].round(3).to_string())
print()
print(f"Net sales, sum of categories: ${categories['net_sales'].sum():,.2f}")
print(f"Net sales, whole file:        ${lines['net_sales'].sum():,.2f}")
print(f"Transactions, sum of categories: {categories['transactions'].sum():,}")
print(f"Transactions, whole file:        {lines['transaction_id'].nunique():,}")
