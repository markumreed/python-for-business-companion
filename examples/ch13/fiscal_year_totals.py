"""Fiscal-year totals, and the same totals over equivalent months."""

import pandas as pd

from finance_data import load_finance

finance = load_finance()
totals = finance.groupby(["fiscal_year", "business_unit"]).agg(
    months=("period", "count"), first=("period", "min"), last=("period", "max"),
    revenue=("revenue", "sum"), profit=("profit", "sum"))  # fmt: skip
print(totals.round(1).to_string())

# Equivalent periods: the months February to November in each fiscal year.
same_months = finance[finance["month"].dt.month.between(2, 11)]
stores = finance[finance["business_unit"] == "Stores"]
same_stores = same_months[same_months["business_unit"] == "Stores"]
full = stores.groupby("fiscal_year")["revenue"].sum()
equivalent = same_stores.groupby("fiscal_year")["revenue"].sum()
table = pd.DataFrame({"full fiscal year": full, "February-November": equivalent})
table.loc["change (%)"] = (table.loc["FY2026"] / table.loc["FY2025"] - 1) * 100
print("Stores revenue (USD thousands)")
print(table.round(1).to_string())
