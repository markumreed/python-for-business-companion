"""Inspect the finance extract's periods before trusting them as dates."""

import pandas as pd

finance = pd.read_csv("data/raw/finance_raw.csv")
print(len(finance), "rows | period is read as", finance["period"].dtype)

# Ask pandas to read every period as a date, as if the column used one format.
try:
    pd.to_datetime(finance["period"])
except ValueError as error:
    print("ValueError:", str(error).splitlines()[0])

# Which rows break the pattern YYYY-MM, and which business unit are they?
iso = finance["period"].str.fullmatch(r"\d{4}-\d{2}")
print("Rows not in YYYY-MM:", int((~iso).sum()), "|",
      finance.loc[~iso, "business_unit"].value_counts().to_dict())  # fmt: skip
print(finance.loc[~iso, ["period", "business_unit", "revenue", "expenses"]]
      .to_string(index=False))  # fmt: skip

# errors="coerce" turns what it cannot read into NaT, silently.
coerced = pd.to_datetime(finance["period"], format="%Y-%m", errors="coerce")
print("Coerced to NaT:", int(coerced.isna().sum()), "rows")
