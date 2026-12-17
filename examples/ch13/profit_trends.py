"""Profit and margin by business unit, month by month."""

from finance_data import load_finance, monthly

finance = load_finance()
profit = monthly(finance, "profit")
margin = monthly(finance, "margin") * 100
recent = profit.loc["2026-06":].copy()
recent.index = recent.index.strftime("%Y-%m")
print("Profit (USD thousands)")
print(recent.round(1).to_string())

# Months with a loss, by unit and fiscal year.
finance["loss"] = finance["profit"] < 0
losses = finance.groupby(["business_unit", "fiscal_year"])["loss"].agg(["sum", "size"])
losses.columns = ["loss months", "months"]
print(losses.to_string())

# The Marketplace's monthly loss and its change from the month before.
market = profit["Marketplace"].dropna()
print("Marketplace, change from the month before:",
      market.diff().dropna().round(1).tolist())  # fmt: skip
print("Marketplace margin (%):", margin["Marketplace"].dropna().round(1).tolist())
