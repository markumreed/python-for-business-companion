"""Appendix I (optional): MultiIndex, concat, melt, and query."""

import pandas as pd

lines = pd.read_csv(
    "data/clean/sales_export_clean.csv", parse_dates=["transaction_date"]
)
lines["net_sales"] = (
    lines["quantity"] * lines["unit_price"] - lines["discount_amount"]
).where(~lines["returned"], 0.0)
two = lines[lines["store_id"].isin(["S01", "S02"])]

# Grouping by two keys gives a MultiIndex: one level per key
by_pair = two.groupby(["store_id", "category"])["net_sales"].sum().round(0)
print(by_pair.index.nlevels, by_pair.loc[("S01", "Kitchen")])
wide = by_pair.unstack("category")  # the inner level becomes columns
print(wide.iloc[:, :3].to_string())

# melt turns the wide table back into one row per store and category
long = wide.reset_index().melt(
    id_vars="store_id", var_name="category", value_name="net"
)
print(long.shape, round(long["net"].sum(), 2) == round(by_pair.sum(), 2))

# concat stacks tables that share columns; keys records where each part came from
jan = two[two["transaction_date"].dt.month == 1].groupby("store_id")["net_sales"].sum()
feb = two[two["transaction_date"].dt.month == 2].groupby("store_id")["net_sales"].sum()
months = pd.concat([jan, feb], keys=["2026-01", "2026-02"], names=["month"]).round(0)
print(months.to_string())

# query writes a filter as an expression; @ refers to a Python variable
floor = 500
print(len(two.query("store_id == 'S02' and net_sales >= @floor")), "lines")
