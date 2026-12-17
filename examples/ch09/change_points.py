"""Percentage-point change, percentage change, and absolute and relative differences."""

import pandas as pd

from campaign_measures import summarize

weeks = pd.read_csv("data/clean/campaigns_clean.csv")
weeks["month"] = weeks["week_start"].str[:7]  # a week belongs to the month it starts in
email = summarize(weeks[weeks["campaign_id"] == "CMP05"], "month")

march = email.loc["2026-03", "conversion_rate"]
april = email.loc["2026-04", "conversion_rate"]
print(f"CMP05 conversion rate: March {march:.3%}, April {april:.3%}")
print(f"Change in percentage points: {(april - march) * 100:+.2f}")
print(f"Percentage change: {(april - march) / march:+.1%}")

campaigns = summarize(weeks, "campaign_id")
cpa_08, cpa_01 = campaigns.loc["CMP08", "cpa"], campaigns.loc["CMP01", "cpa"]
print(f"CPA: CMP08 ${cpa_08:.2f}, CMP01 ${cpa_01:.2f}")
print(f"Absolute difference: ${cpa_08 - cpa_01:.2f} per conversion")
print(f"Relative difference: {(cpa_08 - cpa_01) / cpa_01:+.1%}")
