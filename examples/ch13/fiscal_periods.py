"""Calendar and fiscal periods: HarborPoint's fiscal year starts on February 1."""

import pandas as pd

from finance_data import load_finance

finance = load_finance()
month = finance["month"]

# Derive the fiscal year and quarter from the date, then check the stored labels.
start_year = month.dt.year - (month.dt.month < 2).astype(int)
derived_year = "FY" + start_year.astype(str)
derived_quarter = "Q" + (((month.dt.month - 2) % 12) // 3 + 1).astype(str)
print("Stored labels agree with the rule:",
      bool((derived_year == finance["fiscal_year"]).all()
           and (derived_quarter == finance["fiscal_quarter"]).all()))  # fmt: skip

# pandas can build fiscal quarters too, but it names a fiscal year by its END.
sample = finance[finance["business_unit"] == "Stores"].set_index("period")
sample = sample.loc[["2026-01", "2026-02", "2026-07", "2026-11"],
                    ["fiscal_year", "fiscal_quarter"]]  # fmt: skip
sample["pandas Q-JAN"] = pd.PeriodIndex(sample.index, freq="M").asfreq("Q-JAN")
print(sample.to_string())

# FY2026 by fiscal quarter: how many months of each quarter does the report hold?
fy2026 = finance[finance["fiscal_year"] == "FY2026"]
quarters = fy2026.groupby("fiscal_quarter").agg(
    months=("period", "nunique"), first=("period", "min"), last=("period", "max"),
    revenue=("revenue", "sum"))  # fmt: skip
print(quarters.round(1).to_string())
