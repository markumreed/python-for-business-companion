"""A two-way table of net sales, with totals that must reconcile."""

import pandas as pd

from sales_lines import sales_lines

pd.set_option("display.width", 88)
lines = sales_lines()
table = pd.pivot_table(
    lines,
    values="net_sales",
    index="category",
    columns="store_region",
    aggfunc="sum",  # the default is "mean": always say which you want
    margins=True,  # adds an "All" row and column
)
print((table / 1000).round(1).to_string())  # thousands of USD
print()
print("All/All equals the file's total:",
      round(table.loc["All", "All"], 2) == round(lines["net_sales"].sum(), 2))
print("Rows add to the All column:",
      (table.drop(columns="All").sum(axis=1).round(2) == table["All"].round(2)).all())
