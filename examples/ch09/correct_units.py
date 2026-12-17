"""Correct CMP08's spend from cents to dollars, keeping the raw file unchanged."""

import os

import pandas as pd

raw = pd.read_csv("data/raw/campaigns_raw.csv")
weeks = raw.copy()  # the raw file stays as delivered

# Confirmed by Wen Zhao: from the week of July 6, 2026, the affiliate network's export
# reports CMP08's spend in cents.
in_cents = (weeks["campaign_id"] == "CMP08") & (weeks["week_start"] >= "2026-07-06")
weeks["spend_corrected"] = in_cents
weeks.loc[in_cents, "spend"] = (weeks.loc[in_cents, "spend"] / 100).round(2)

os.makedirs("output", exist_ok=True)
weeks.to_csv("output/campaigns_clean.csv", index=False, float_format="%.2f")

cmp08 = weeks[weeks["campaign_id"] == "CMP08"]
cpc = (cmp08["spend"] / cmp08["clicks"]).groupby(cmp08["spend_corrected"])
print("Rows before and after:", len(raw), len(weeks))
print("Weeks corrected:", int(weeks["spend_corrected"].sum()))
print("CMP08 cost per click by spend_corrected:")
print(cpc.agg(["size", "min", "max"]).round(3).to_string())
print(f"Total spend, raw: ${raw['spend'].sum():,.2f}")
print(f"Total spend, corrected: ${weeks['spend'].sum():,.2f}")
