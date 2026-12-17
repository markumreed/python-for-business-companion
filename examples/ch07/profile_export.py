"""A data-quality profile of the raw export: one count for each rule in the data
dictionary that a program can check. Nothing in the file is changed."""

import pandas as pd

raw = pd.read_csv("data/raw/sales_export_raw.csv")
CATEGORIES = ["Kitchen", "Bedding & Bath", "Small Appliances", "Home Decor", "Storage"]
STORES = ["S01", "S02", "S03", "S04", "S05", "S06", "S07", "S08", "WEB"]

print("Rows:", len(raw))
missing = raw.isna().sum()
print("Missing values, in the columns that have any:")
print(missing[missing > 0].to_string())

print("Completeness and uniqueness")
print("  exact duplicate rows:          ", raw.duplicated().sum())
print("  repeated line_id (the key):    ", raw["line_id"].duplicated().sum())
print("  repeated transaction_id:       ", raw["transaction_id"].duplicated().sum())
members = raw["customer_id"].dropna()
print("  repeated customer_id (members):", members.duplicated().sum())

print("Validity")
in_period = raw["transaction_date"].between("2026-01-01", "2026-12-10")
print("  dates outside the period:      ", (~in_period).sum())
print("  store IDs not in the list:     ", (~raw["store_id"].isin(STORES)).sum())
print("  quantity below 1:              ", (raw["quantity"] < 1).sum())
print("  discount above gross sales:    ",
      (raw["discount_amount"] > raw["quantity"] * raw["unit_price"]).sum())  # fmt: skip

print("Consistency")
print("  category labels in use:        ", raw["category"].nunique())
print("  lines with an unlisted label:  ", (~raw["category"].isin(CATEGORIES)).sum())

print("Unusual but allowed")
print("  quantity of 50 or more:        ", (raw["quantity"] >= 50).sum())
