# An independent check of affiliate_commission: recompute every week with Decimal.
import csv
from decimal import Decimal

from harborpoint_metrics import affiliate_commission

weeks, agree = 0, 0
with open("data/synthetic/campaigns.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        in_quarter = "2026-01-01" <= row["week_start"] <= "2026-03-31"
        if row["campaign_id"] != "CMP08" or not in_quarter:
            continue
        revenue = Decimal(row["attributed_revenue"])  # exact, from the file's text
        if revenue <= Decimal("2000.00"):
            exact = revenue * Decimal("0.08")
        else:
            exact = Decimal("160.00") + (revenue - Decimal("2000.00")) * Decimal("0.12")
        expected = round(exact, 2)
        actual = affiliate_commission(float(row["attributed_revenue"]))
        weeks += 1
        if Decimal(f"{actual:.2f}") == expected:
            agree += 1
        else:
            print("Disagree:", row["week_start"], actual, expected)
print("Weeks checked:", weeks, "| agree to the cent:", agree)
