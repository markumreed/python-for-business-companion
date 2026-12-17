"""Four ways to get a campaign measure wrong, with the numbers each produces."""

import pandas as pd

from campaign_measures import add_measures, summarize

weeks = pd.read_csv("data/clean/campaigns_clean.csv")
campaigns = summarize(weeks, ["channel", "campaign_id"])
channels = summarize(weeks, "channel")

added = campaigns.loc["Search", "ctr"].sum()  # 1. adding two campaigns' rates
print(f"Search CTR by adding rates: {added:.2%} | "
      f"pooled: {channels.loc['Search', 'ctr']:.2%}")  # fmt: skip

weekly = add_measures(weeks)  # 2. averaging weekly rates
print(f"Display conversion rate, mean of weeks: "
      f"{weekly[weekly['channel'] == 'Display']['conversion_rate'].mean():.2%}"
      f" | pooled: {channels.loc['Display', 'conversion_rate']:.2%}")  # fmt: skip

raw = summarize(pd.read_csv("data/raw/campaigns_raw.csv"), "campaign_id")  # 3. units
print(f"CMP08 from the raw file: CPA ${raw.loc['CMP08', 'cpa']:,.2f}, "
      f"ROAS {raw.loc['CMP08', 'roas']:.2f}")  # fmt: skip

totals = summarize(weeks, "campaign_id")  # 4. totals over different run lengths
for cid in ["CMP02", "CMP08"]:
    n_weeks, conversions = totals.loc[cid, ["weeks", "conversions"]].astype(int)
    print(f"{cid}: {n_weeks} weeks, {conversions} conversions, "
          f"{conversions / n_weeks:.1f} per week")  # fmt: skip
