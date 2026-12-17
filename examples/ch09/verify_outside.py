"""Three campaign-weeks and two totals, read with the csv module and Decimal."""

import csv
from decimal import Decimal

with open("data/clean/campaigns_clean.csv", newline="", encoding="utf-8") as f:
    weeks = list(csv.DictReader(f))  # every value is text: nothing is computed yet

chosen = [("CMP10", "2026-06-01"), ("CMP08", "2026-07-06"), ("CMP05", "2026-04-06")]
for row in weeks:
    if (row["campaign_id"], row["week_start"]) in chosen:
        print(row["campaign_id"], row["week_start"], row["clicks"],
              row["conversions"], row["spend"], row["spend_corrected"])  # fmt: skip

display = [r for r in weeks if r["channel"] == "Display"]
clicks = sum(int(r["clicks"]) for r in display)
conversions = sum(int(r["conversions"]) for r in display)
print("Display clicks:", clicks, "| conversions:", conversions)
rate = (Decimal(conversions) / Decimal(clicks)).quantize(Decimal("0.000001"))
print("Display pooled conversion rate:", rate)

spend = sum(Decimal(r["spend"]) for r in weeks)
total = sum(int(r["conversions"]) for r in weeks)
print("All campaigns: spend", spend, "| conversions", total,
      "| CPA", (spend / total).quantize(Decimal("0.01")))  # fmt: skip
