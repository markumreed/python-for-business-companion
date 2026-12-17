"""Lines with quantity 0: the register's record of an item scanned and then voided."""

import pandas as pd

raw = pd.read_csv("data/raw/sales_export_raw.csv")
SHOWN = ["line_id", "transaction_id", "product_name", "quantity", "unit_price"]

voided = raw[raw["quantity"] == 0]
print("Lines with quantity 0:", len(voided))
print("Of them, line_id ending in V:", voided["line_id"].str.endswith("V").sum())
gross = (voided["quantity"] * voided["unit_price"]).sum()
print("Gross sales on them:", gross, "| discounts:", voided["discount_amount"].sum())
sold = raw.loc[raw["quantity"] > 0, "transaction_id"]
print("In transactions that also have a sold line:",
      voided["transaction_id"].isin(sold).sum())  # fmt: skip
print("Stores with voided lines:", voided["store_id"].nunique())
print(raw.loc[raw["transaction_id"] == "T0000088", SHOWN].to_string())
