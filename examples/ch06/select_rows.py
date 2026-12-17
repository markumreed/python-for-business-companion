"""Selecting columns and rows from Riverside's March lines: [], loc (labels), iloc
(positions), isin (membership), and sort_values."""

import pandas as pd

export = pd.read_csv("data/raw/sales_export_raw.csv")
in_march = (export["transaction_date"] >= "2026-03-01") & (
    export["transaction_date"] <= "2026-03-31"
)
march = export[(export["store_id"] == "S02") & in_march]

# One column name gives a Series; a list of names gives a DataFrame.
print(type(march["product_name"]).__name__,
      type(march[["product_name", "quantity"]]).__name__)  # fmt: skip

# Rows keep the labels they had in the full export.
print("First three labels:", march.index[:3].tolist())
print("loc[5660]: ", march.loc[5660, "product_name"])  # the row labeled 5660
print("iloc[0]:   ", march.iloc[0]["product_name"])  # the first row, by position

# Inspect one transaction's records: a mask with loc, and only the columns needed.
shown = ["line_id", "product_name", "quantity", "unit_price", "discount_amount"]
print(march.loc[march["transaction_id"] == "T0002504", shown])

# Membership: lines whose category is any of the listed values.
chosen = march[march["category"].isin(["Kitchen", "Small Appliances"])]
print("Kitchen or Small Appliances lines:", len(chosen))

# Sorting: highest price first; ties in line order.
by_price = march.sort_values(["unit_price", "line_id"], ascending=[False, True])
print(by_price[["line_id", "product_name", "unit_price", "quantity"]].head())
