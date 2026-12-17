"""A first grouped summary: Riverside's kept March lines by category, reconciled to
the store total."""

import pandas as pd

export = pd.read_csv("data/raw/sales_export_raw.csv")
in_march = (export["transaction_date"] >= "2026-03-01") & (
    export["transaction_date"] <= "2026-03-31"
)
march = export[(export["store_id"] == "S02") & in_march]
march["net_sales"] = march["quantity"] * march["unit_price"] - march["discount_amount"]
kept = march[~march["returned"]]

summary = kept.groupby("category").agg(
    lines=("line_id", "size"),
    transactions=("transaction_id", "nunique"),
    units=("quantity", "sum"),
    net_sales=("net_sales", "sum"),
)
print(summary.sort_values("net_sales", ascending=False).round(2))

# Reconcile: the groups' totals must add up to the store's.
print(f"Categories' net sales: ${summary['net_sales'].sum():,.2f}"
      f" | store: ${kept['net_sales'].sum():,.2f}")  # fmt: skip
print("Categories' lines:", summary["lines"].sum(), "| store:", len(kept))
print("Categories' transactions:", summary["transactions"].sum(),
      "| store:", kept["transaction_id"].nunique())  # fmt: skip
