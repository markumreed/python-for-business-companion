# Conversion rates for the weeks that began in March 2026, with the shared function.
import csv

from harborpoint_metrics import conversion_rate, format_rate

totals = {}  # campaign name -> [clicks, conversions]
with open("data/synthetic/campaigns.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        if "2026-03-01" <= row["week_start"] <= "2026-03-31":
            name = row["campaign_name"]
            if name not in totals:
                totals[name] = [0, 0]
            totals[name][0] += int(row["clicks"])
            totals[name][1] += int(row["conversions"])

rates = {}
for name in totals:
    clicks, conversions = totals[name]
    rates[name] = conversion_rate(conversions, clicks)
for name in sorted(rates, key=lambda name: rates[name], reverse=True):
    clicks, conversions = totals[name]
    rate = format_rate(rates[name])
    print(f"{name:<28} {conversions:>4} of {clicks:>6,} clicks {rate:>5}")
