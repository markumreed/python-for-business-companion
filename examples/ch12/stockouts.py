"""Stockout rate at each distribution center, with three denominators."""

import pandas as pd

inventory = pd.read_csv("data/raw/inventory_raw.csv")
inventory["stockout"] = inventory["on_hand_units"] == 0

# How many snapshots does each distribution center have each Monday?
per_week = inventory.groupby(["snapshot_date", "location_id"]).size().unstack()
mondays = per_week.index.tolist()
print("Mondays:", len(mondays), mondays[0], "to", mondays[-1])
print("Snapshots per Monday:", sorted(set(per_week.stack().dropna().astype(int))))
print("Mondays with no snapshot:")
print(per_week[per_week.isna().any(axis=1)].to_string())

# Three denominators for the same stockouts.
taken = inventory.groupby("location_id")["stockout"].agg(["sum", "size"])
taken["per snapshot taken"] = taken["sum"] / taken["size"]
products = inventory["product_id"].nunique()
taken["per product-week"] = taken["sum"] / (products * len(mondays))
# A missing snapshot is the products counted at the other center that Monday.
expected = per_week.max(axis=1)
missing = per_week.fillna(0).rsub(expected, axis=0).sum()
taken["gaps as stockouts"] = (taken["sum"] + missing) / (taken["size"] + missing)
print((taken.drop(columns=["sum", "size"]) * 100).round(2).to_string())
print("Stockouts:", taken["sum"].to_dict())
print("Snapshots taken:", taken["size"].to_dict())
print("Snapshots missing:", missing.astype(int).to_dict())
