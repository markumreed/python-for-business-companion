"""Appendix B: the pandas operations the book uses, on the cleaned sales export."""

import pandas as pd

lines = pd.read_csv(
    "data/clean/sales_export_clean.csv", parse_dates=["transaction_date"]
)
stores = pd.read_csv("data/synthetic/stores.csv")

# Inspect
print(lines.shape, lines["transaction_id"].nunique(), lines["customer_id"].isna().sum())

# Calculated columns: net sales are zero for a returned line
gross = lines["quantity"] * lines["unit_price"] - lines["discount_amount"]
lines["net_sales"] = gross.where(~lines["returned"], 0.0)

# Select, filter, sort
web = lines.loc[lines["channel"] == "Online", ["transaction_date", "net_sales"]]
top = web.sort_values(["net_sales", "transaction_date"], ascending=[False, True])
print(top.head(2).to_string(index=False))

# Group and aggregate (named aggregation)
by_store = lines.groupby("store_id").agg(
    net_sales=("net_sales", "sum"), transactions=("transaction_id", "nunique")
)

# Merge a lookup table, checking that each store appears once in it
by_store = by_store.merge(
    stores[["store_id", "store_type"]], on="store_id", how="left", validate="1:1"
)
print(by_store.groupby("store_type")["net_sales"].sum().round(0).to_string())

# Pivot table: the aggregation is stated, never left to the default mean
pivot = lines.pivot_table(
    index="category", columns="channel", values="net_sales", aggfunc="sum"
)
print((pivot / 1000).round(1).to_string())

# Dates: month labels and a monthly resample of daily totals
daily = lines.groupby("transaction_date")["net_sales"].sum()
monthly = daily.resample("MS").sum()
print(monthly.index[0].strftime("%Y-%m"), round(monthly.iloc[0], 2), len(monthly))
