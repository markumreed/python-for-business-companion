"""Each campaign's rank on four totals and on the rate that divides each one."""

import pandas as pd

from campaign_measures import summarize

weeks = pd.read_csv("data/clean/campaigns_clean.csv")
table = summarize(weeks, "campaign_id")

# Rank 1 is the largest value, except for CPA, where rank 1 is the cheapest.
pairs = [
    ("conversions", "conversion_rate", "cvr", False),
    ("spend", "cpa", "cpa", True),
    ("clicks", "ctr", "ctr", False),
    ("attributed_revenue", "roas", "roas", False),
]
ranks = pd.DataFrame(index=table.index)
for total, rate, label, low_is_first in pairs:
    ranks[total.replace("attributed_", "")] = table[total].rank(ascending=False)
    ranks[label] = table[rate].rank(ascending=low_is_first)
print(ranks.astype(int).sort_values("conversions").to_string())
print("Attributed revenue, CMP01 and CMP05:",
      table.loc[["CMP01", "CMP05"], "attributed_revenue"].round(2).tolist())
