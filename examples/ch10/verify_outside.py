"""The margin, CMP07's profit after spend, and November's overlap, outside pandas."""

import csv
import datetime as dt
from decimal import Decimal


def rows(path: str) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


net = cost = Decimal("0")
for r in rows("data/clean/sales_export_clean.csv"):
    if r["store_id"] == "WEB" and r["returned"] == "False" and r["unit_cost"]:
        quantity = int(r["quantity"])
        net += quantity * Decimal(r["unit_price"]) - Decimal(r["discount_amount"])
        cost += quantity * Decimal(r["unit_cost"])
margin = (net - cost) / net
print("Margin", round(margin, 4), "| break-even ROAS", round(1 / margin, 2))

weeks = rows("data/clean/campaigns_clean.csv")
cmp07 = [r for r in weeks if r["campaign_id"] == "CMP07"]
spend = sum(Decimal(r["spend"]) for r in cmp07)
revenue = sum(Decimal(r["attributed_revenue"]) for r in cmp07)
print("CMP07 ROAS", round(revenue / spend, 2), "| gross profit less spend",
      round(revenue * margin - spend, 2))  # fmt: skip

november = {r["week_start"] for r in weeks if r["week_start"].startswith("2026-11")}
credited = sum(int(r["conversions"]) for r in weeks if r["week_start"] in november)
placed = 0
for r in rows("data/synthetic/orders.csv"):
    day = dt.date.fromisoformat(r["order_date"])
    monday = day - dt.timedelta(days=day.weekday())
    placed += monday.isoformat() in november
print("November weeks: conversions", credited, "| orders placed", placed)
