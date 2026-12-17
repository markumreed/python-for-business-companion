"""Fiscal year-to-date totals: a running sum that restarts each fiscal year."""

from finance_data import load_finance

finance = load_finance()
finance = finance.sort_values(["business_unit", "month"])
group = finance.groupby(["business_unit", "fiscal_year"])
finance["revenue_ytd"] = group["revenue"].cumsum()
finance["profit_ytd"] = group["profit"].cumsum()
finance["months_reported"] = group.cumcount() + 1

# Year-to-date through November: month 10 of each fiscal year, unit by unit.
november = finance[finance["month"].dt.month == 11]
shown = ["period", "fiscal_year", "business_unit", "months_reported", "revenue_ytd",
         "profit_ytd"]  # fmt: skip
print(november[shown].round(1).to_string(index=False))
