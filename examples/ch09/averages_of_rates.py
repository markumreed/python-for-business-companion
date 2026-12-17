"""The average of campaigns' rates against the rate of the pooled totals."""

import pandas as pd

from campaign_measures import COUNTS, add_measures, summarize

weeks = pd.read_csv("data/clean/campaigns_clean.csv")
campaigns = summarize(weeks, "campaign_id")
pooled = add_measures(weeks[COUNTS].sum().to_frame().T).iloc[0]  # one row: all weeks

for measure in ["ctr", "conversion_rate", "cpa", "roas"]:
    print(f"{measure:<16} mean of 10 campaigns {campaigns[measure].mean():8.4f}"
          f"   pooled {pooled[measure]:8.4f}")  # fmt: skip

weights = campaigns["clicks"] / campaigns["clicks"].sum()
weighted = (campaigns["conversion_rate"] * weights).sum()
print("Click-weighted average of campaign conversion rates:", round(weighted, 4))

display = add_measures(weeks[weeks["channel"] == "Display"])  # one rate per week
print("Display, mean of weekly conversion rates:",
      round(display["conversion_rate"].mean(), 4))  # fmt: skip
print("Display, pooled conversion rate:",
      round(display["conversions"].sum() / display["clicks"].sum(), 4))  # fmt: skip
first = display.nsmallest(1, "clicks")
print(first[["campaign_id", "week_start", "clicks", "conversions",
             "conversion_rate"]].round(4).to_string(index=False))  # fmt: skip
