"""Where did profit change? Each unit's profit on the same ten months of each fiscal
year, and its share of the company's change."""

import pandas as pd

from evidence import UNITS, load_finance

finance = load_finance()
same = finance[finance["month"].dt.month.between(2, 11)]
measures = ["revenue", "expenses", "profit"]
table = same.pivot_table(index="business_unit", columns="fiscal_year",
                         values=measures, aggfunc="sum")  # fmt: skip
table = table.reindex(UNITS).fillna(0)  # the Marketplace did not exist in FY2025
change = table.xs("FY2026", axis=1, level=1) - table.xs("FY2025", axis=1, level=1)
bridge = pd.DataFrame({
    "profit_FY2025": table[("profit", "FY2025")],
    "profit_FY2026": table[("profit", "FY2026")],
    "revenue_change": change["revenue"],
    "expense_change": change["expenses"],
    "profit_change": change["profit"],
})  # fmt: skip
bridge.loc["Company"] = bridge.sum()
bridge.index.name = None
print(bridge.round(1).to_string())
units = bridge.loc[UNITS, "profit_change"]
company = bridge.loc["Company", "profit_change"]
adds_up = round(units.sum(), 1) == round(company, 1)
print("\nUnit changes add up to the company's:", adds_up)
