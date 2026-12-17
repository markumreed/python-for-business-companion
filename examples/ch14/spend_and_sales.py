"""Weekly advertising spend beside weekly net sales: how closely do they move together,
and how much of that comes from five weeks in November?"""

import pandas as pd

from evidence import weekly

weeks = weekly()
both = weeks.dropna(subset=["ad_spend"])  # the weeks the campaign file covers
first, last = both.index.min(), both.index.max()
print(f"Weeks with spend: {len(both)}, {first:%Y-%m-%d} to {last:%Y-%m-%d};"
      f" days in each: {sorted(set(both['days']))}")  # fmt: skip

measures = ["ad_spend", "web_sales", "store_sales"]
print("\nCorrelation, all 48 weeks:")
print(both[measures].corr().round(2).to_string())

november = both.index.month == 11
print(f"\nCorrelation, the {(~november).sum()} weeks outside November:")
print(both.loc[~november, measures].corr().round(2).to_string())

october, november = both[both.index.month == 10], both[both.index.month == 11]
print("\nAverage week, October and November:")
averages = pd.DataFrame({"October": october[measures].mean(),
                         "November": november[measures].mean()})  # fmt: skip
averages["change_%"] = (averages["November"] / averages["October"] - 1) * 100
print(averages.round(1).to_string())
print("Highest week of web sales:", f"{both['web_sales'].idxmax():%Y-%m-%d}")
