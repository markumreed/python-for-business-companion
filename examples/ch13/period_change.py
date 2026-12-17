"""Month-over-month and year-over-year change, with the prior value as denominator."""

import pandas as pd

from finance_data import load_finance, monthly

finance = load_finance()
stores = monthly(finance, "revenue")["Stores"]
# A regular monthly index first: a missing month would otherwise shift the comparison.
stores = stores.asfreq("MS")
print("Months:", len(stores), "| missing:", int(stores.isna().sum()),
      "| in time order:", stores.index.is_monotonic_increasing)  # fmt: skip

table = pd.DataFrame({"revenue": stores,
                      "prior month": stores.shift(1),
                      "change %": stores.pct_change() * 100,
                      "a year earlier": stores.shift(12),
                      "yearly change %": stores.pct_change(periods=12) * 100})
table.index = table.index.strftime("%Y-%m")
print(table.loc["2026-09":].round(1).to_string())

# The denominator is the prior value. Dividing by the current value understates growth.
now, before = stores["2026-11-01"], stores["2026-10-01"]
print(f"Right: ({now} - {before}) / {before} = {(now - before) / before:.1%}")
print(f"Wrong: ({now} - {before}) / {now} = {(now - before) / now:.1%}")

# For a rate such as margin, report the change in percentage points.
by_year = finance.groupby(["business_unit", "fiscal_year"])[["revenue", "profit"]].sum()
margin = (by_year["profit"] / by_year["revenue"]).unstack()
print("E-commerce margin: FY2025 {:.1%}, FY2026 {:.1%}, change {:+.1f} points".format(
    margin.loc["E-commerce", "FY2025"], margin.loc["E-commerce", "FY2026"],
    (margin.loc["E-commerce", "FY2026"] - margin.loc["E-commerce", "FY2025"]) * 100))
