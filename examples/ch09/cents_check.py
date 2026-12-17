"""Was CMP08's spend recorded in cents? Two checks, campaign by campaign."""

import pandas as pd

raw = pd.read_csv("data/raw/campaigns_raw.csv")
raw["cpc"] = raw["spend"] / raw["clicks"]  # dollars per click, week by week
raw["from_jul6"] = raw["week_start"] >= "2026-07-06"
raw["whole_dollars"] = raw["spend"] == raw["spend"].round(0)

check = raw.groupby(["campaign_id", "from_jul6"])["cpc"].median().unstack()
check.columns = ["cpc_before", "cpc_from_jul6"]
later = raw[raw["from_jul6"]].groupby("campaign_id")
check["weeks_from_jul6"] = later.size().reindex(check.index, fill_value=0)
check["whole_dollar_weeks"] = later["whole_dollars"].sum().reindex(
    check.index, fill_value=0)  # CMP03 ended in May: none of its weeks are later
print(check.round(3).to_string())
print(raw.loc[raw["campaign_id"] == "CMP08", ["week_start", "clicks", "spend"]]
      .iloc[25:28].to_string(index=False))  # fmt: skip
