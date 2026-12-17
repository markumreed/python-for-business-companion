"""Calculated, flag, and conditional columns for Riverside's March lines, then the
totals they support. Each new column is computed for every row at once."""

import numpy as np
import pandas as pd

export = pd.read_csv("data/raw/sales_export_raw.csv")
in_march = (export["transaction_date"] >= "2026-03-01") & (
    export["transaction_date"] <= "2026-03-31"
)
march = export[(export["store_id"] == "S02") & in_march]

march["gross_sales"] = march["quantity"] * march["unit_price"]
march["net_sales"] = march["gross_sales"] - march["discount_amount"]
march["cogs"] = march["quantity"] * march["unit_cost"]
march["discounted"] = march["discount_amount"] > 0  # a flag: True or False
# A conditional value: 0 for a returned line, its net sales otherwise.
march["kept_net_sales"] = np.where(march["returned"], 0.0, march["net_sales"])

shown = ["product_name", "quantity", "net_sales", "returned", "kept_net_sales"]
print(march[shown].head(3))
print("Discounted lines:", march["discounted"].sum())
print(f"Gross sales, all lines:    ${march['gross_sales'].sum():,.2f}")
print(f"Net sales, all lines:      ${march['net_sales'].sum():,.2f}")
print(f"Net sales, kept lines:     ${march['kept_net_sales'].sum():,.2f}")

kept = march[~march["returned"]]  # ~ means "not": the lines that were not returned
net, cogs = kept["net_sales"].sum(), kept["cogs"].sum()
print(f"COGS, kept lines:          ${cogs:,.2f}")
print(f"Gross margin, kept lines:  {(net - cogs) / net:.1%}")
