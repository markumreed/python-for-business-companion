"""How many sales did Riverside make in March 2026? Count rows, then entities."""

import pandas as pd

export = pd.read_csv("data/raw/sales_export_raw.csv")

# A Boolean mask: one True or False for every row of the export.
is_riverside = export["store_id"] == "S02"
in_march = (export["transaction_date"] >= "2026-03-01") & (
    export["transaction_date"] <= "2026-03-31"
)
print("Riverside rows in the export:", is_riverside.sum(), "of", len(is_riverside))

march = export[is_riverside & in_march]  # keep the rows where both are True
print("Lines (rows):", len(march))
print("Transactions:", march["transaction_id"].nunique())
print("Units:", march["quantity"].sum())
print("Products:", march["product_id"].nunique())
print("Loyalty members:", march["customer_id"].nunique())
print("Lines with no member ID:", march["customer_id"].isna().sum())
print("Returned lines:", march["returned"].sum())
