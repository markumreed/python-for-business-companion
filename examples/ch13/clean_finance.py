"""Repair the finance extract: one date format, one unit, and every month present."""

from pathlib import Path

import pandas as pd

MONEY = ["revenue", "expenses", "budget_revenue", "budget_expenses"]
raw = pd.read_csv("data/raw/finance_raw.csv")
correction = pd.read_csv("data/raw/finance_correction_2026-10.csv")
finance = raw.copy()  # the raw file stays as delivered

# 1. Parse each format explicitly, so a value in neither raises an error, not NaT.
iso = finance["period"].str.fullmatch(r"\d{4}-\d{2}")
month = pd.Series(pd.NaT, index=finance.index, dtype="datetime64[us]")
month[iso] = pd.to_datetime(finance.loc[iso, "period"], format="%Y-%m")
month[~iso] = pd.to_datetime(finance.loc[~iso, "period"], format="%b-%Y")
finance["period"] = month.dt.strftime("%Y-%m")

# 2. Confirmed by Finance: the settlement system reports dollars, not thousands.
in_dollars = ~iso
finance["units_corrected"] = in_dollars
finance.loc[in_dollars, MONEY] = finance.loc[in_dollars, MONEY] / 1000

# 3. Add the E-commerce row for October 2026 from Finance's correction file.
finance["from_correction"] = False
correction["units_corrected"] = False
correction["from_correction"] = True
finance = pd.concat([finance, correction], ignore_index=True)

# Checks: one row per unit and month, and rows = raw rows + correction rows.
assert not finance.duplicated(["period", "business_unit"]).any()
assert len(finance) == len(raw) + len(correction)
units = ["Stores", "E-commerce", "Marketplace"]
finance["unit_order"] = finance["business_unit"].map(units.index)
finance = finance.sort_values(["period", "unit_order"]).drop(columns="unit_order")
print(f"Rows: {len(raw)} raw + {len(correction)} correction = {len(finance)}")
shown = ["period", "business_unit", "revenue", "expenses", "units_corrected",
         "from_correction"]  # fmt: skip
print(finance.loc[finance["business_unit"] != "Stores", shown].tail(6)
      .to_string(index=False))  # fmt: skip

Path("output").mkdir(exist_ok=True)
finance.to_csv("output/finance_clean.csv", index=False, float_format="%.1f")
