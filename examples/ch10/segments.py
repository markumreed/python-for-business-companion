"""New customers' share of online orders, beside the members who joined each month."""

import pandas as pd

orders = pd.read_csv("data/synthetic/orders.csv", parse_dates=["order_date"])
members = pd.read_csv("data/synthetic/customers.csv", parse_dates=["join_date"])
orders = orders[orders["order_date"] < "2026-12-01"]  # whole months only

month = orders["order_date"].dt.strftime("%Y-%m")
table = pd.crosstab(month, orders["customer_segment"])
table["new_pct"] = table["New"] / table[["Guest", "New", "Returning"]].sum(axis=1) * 100
joined = members[members["join_date"].dt.year == 2026]
table["joined"] = joined.groupby(joined["join_date"].dt.strftime("%Y-%m")).size()
table["joined_to_date"] = table["joined"].cumsum()
print(table.round(1).to_string())

opening = members[members["join_date"] == "2026-08-15"]
print("Joined on Aug 15:", len(opening), "| home store S08:",
      (opening["home_store_id"] == "S08").sum())  # fmt: skip
