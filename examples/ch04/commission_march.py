# The partner network's March weeks under the proposed commission and two readings.
import csv

from harborpoint_metrics import affiliate_commission

print(f"{'Week of':<11}{'Revenue':>10}{'Fee paid':>10}{'Tiered':>9}{'12% of all':>12}")
fees, tiered, whole = 0.0, 0.0, 0.0
with open("data/synthetic/campaigns.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        in_march = "2026-03-01" <= row["week_start"] <= "2026-03-31"
        if row["campaign_id"] != "CMP08" or not in_march:
            continue
        revenue = float(row["attributed_revenue"])
        fee = float(row["spend"])  # what HarborPoint paid under the current agreement
        proposed = affiliate_commission(revenue)
        misread = round(revenue * 0.12, 2)  # 12% of the whole week once over $2,000
        fees += fee
        tiered += proposed
        whole += misread
        print(f"{row['week_start']:<11}{revenue:>10,.2f}{fee:>10.2f}"
              f"{proposed:>9.2f}{misread:>12.2f}")  # fmt: skip
print(f"{'March':<11}{'':>10}{fees:>10,.2f}{tiered:>9,.2f}{whole:>12,.2f}")
