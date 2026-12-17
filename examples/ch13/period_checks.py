"""Are the amounts in one unit, and is every business unit present every month?"""

import pandas as pd

finance = pd.read_csv("data/raw/finance_raw.csv")
iso = finance["period"].str.fullmatch(r"\d{4}-\d{2}")
month = pd.Series(pd.NaT, index=finance.index, dtype="datetime64[us]")
month[iso] = pd.to_datetime(finance.loc[iso, "period"], format="%Y-%m")
month[~iso] = pd.to_datetime(finance.loc[~iso, "period"], format="%b-%Y")
finance["month"] = month.dt.to_period("M")

# The dictionary says thousands of dollars. Compare the units' typical monthly amounts.
money = ["revenue", "expenses", "budget_revenue", "budget_expenses"]
print(finance.groupby("business_unit")[money].median().to_string())

# Each unit should have one row for every month from its first to the last reported.
last = finance["month"].max()
for unit, rows in finance.groupby("business_unit"):
    expected = pd.period_range(rows["month"].min(), last, freq="M")
    missing = expected.difference(rows["month"])
    repeated = rows["month"].duplicated().sum()
    print(f"{unit:<12} {rows['month'].min()} to {last}: {len(rows)} of"
          f" {len(expected)} months | missing {missing.astype(str).tolist()}"
          f" | repeated {repeated}")  # fmt: skip
