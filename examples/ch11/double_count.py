"""Joined correctly, then aggregated at the wrong level."""

import pandas as pd

orders = pd.read_csv("data/synthetic/orders.csv")
shipments = pd.read_csv("data/clean/shipments_clean.csv")
joined = orders.merge(shipments, on="order_id", how="inner", validate="one_to_many")
print("Orders shipped:", joined["order_id"].nunique(), "| joined rows:", len(joined))

# 1. Counting rows of the joined table counts shipments, not orders.
priority = joined[joined["service_level"] == "Priority"]
print("Priority 'orders' by rows:", len(priority),
      "| by distinct order_id:", priority["order_id"].nunique())  # fmt: skip

# 2. The mean of a shipment-level column is a mean per shipment, not per order.
per_order = joined.groupby("order_id")["shipping_cost"].sum()
print(f"Mean shipping cost per row ${joined['shipping_cost'].mean():.2f} | "
      f"per order ${per_order.mean():.2f}")  # fmt: skip
