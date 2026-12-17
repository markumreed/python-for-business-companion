"""What each step of the assistant's highlights does to the numbers."""

import pandas as pd

from finance_data import load_finance

raw = pd.read_csv("data/raw/finance_raw.csv")
clean = load_finance()

# Parsing: errors="coerce" turned every period it could not read into NaT, then dropna.
lost = raw[pd.to_datetime(raw["period"], format="%Y-%m", errors="coerce").isna()]
print("Rows dropped:", len(lost), lost["business_unit"].unique().tolist(),
      "| their revenue (thousands):", lost["revenue"].sum() / 1000)  # fmt: skip

# Filling: the missing E-commerce month became a zero instead of 54.0.
october = clean.query("period == '2026-10' and business_unit == 'E-commerce'")
print("E-commerce October: filled 0.0 | Finance's corrected figure:",
      october["revenue"].item())  # fmt: skip

# Periods: FY2026 holds ten months; FY2025 holds twelve.
print("Months per fiscal year:",
      clean.groupby("fiscal_year")["period"].nunique().to_dict())  # fmt: skip

# Denominator: the assistant divided by the new value, not the old.
new, old = 2662.3, 3129.9
print(f"Change on the assistant's own totals: by new {(new - old) / new:.1%},"
      f" by old {(new - old) / old:.1%}")  # fmt: skip

# The corrected comparison: the same months, every unit, every month present.
same = clean[clean["month"].dt.month.between(2, 11)]
totals = same.groupby("fiscal_year")["revenue"].sum()
no_market = same[same["business_unit"] != "Marketplace"]
totals_2 = no_market.groupby("fiscal_year")["revenue"].sum()
print(f"February-November, all units: {totals['FY2025']:.1f} -> {totals['FY2026']:.1f}"
      f" ({totals['FY2026'] / totals['FY2025'] - 1:+.1%})")  # fmt: skip
print(f"February-November, Stores and E-commerce: {totals_2['FY2025']:.1f} ->"
      f" {totals_2['FY2026']:.1f} ({totals_2['FY2026'] / totals_2['FY2025'] - 1:+.1%})")

# Quarters: calendar quarter 4 of 2026 holds October and November only.
months_in_q4 = clean.loc[clean["month"] >= "2026-10-01", "period"].nunique()
print("Months reported in October-December 2026:", months_in_q4)
