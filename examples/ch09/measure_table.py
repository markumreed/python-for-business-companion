"""Each campaign's counts and dollars, then its measures from the sums."""

import pandas as pd

from campaign_measures import summarize

weeks = pd.read_csv("data/clean/campaigns_clean.csv")
table = summarize(weeks, ["campaign_id", "channel"])

counts = ["weeks", "clicks", "conversions", "spend"]
print(table[counts].to_string())
rates = ["ctr", "conversion_rate", "cpc", "cpa", "roas"]
print(table[rates].round(4).to_string())
