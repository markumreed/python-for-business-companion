"""Exact duplicate rows: the same line, with every value repeated, is one sale
recorded twice. A repeated identifier on its own is not the same thing."""

import pandas as pd

raw = pd.read_csv("data/raw/sales_export_raw.csv")
SHOWN = ["line_id", "transaction_id", "transaction_date", "store_id", "quantity",
         "unit_price"]  # fmt: skip

copies = raw.duplicated()  # True for each row that repeats an earlier row exactly
print("Exact duplicate rows:", copies.sum())
print("Where they are:")
print(raw[copies].groupby(["store_id", "transaction_date"]).size().to_string())
print("Transactions affected:", raw.loc[copies, "transaction_id"].nunique())

every_copy = raw[raw.duplicated(keep=False)]  # the first copy too
print(every_copy[SHOWN].head(4).to_string())

same_key = raw["line_id"].duplicated()
print("Rows whose line_id repeats an earlier row:", same_key.sum())
print("Same rows as the exact duplicates:", same_key.equals(copies))
