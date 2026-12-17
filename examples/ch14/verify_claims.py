"""Recompute three of the figures behind the claims without pandas: two profit totals
with csv and Decimal, and the correlation from its definition."""

import csv
import datetime as dt
import math
from collections import defaultdict
from decimal import Decimal

from evidence import weekly


def rows(path: str) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


# 1 and 2. Profit, February to November, by fiscal year: Stores and the company.
profit = defaultdict(Decimal)
for r in rows("data/clean/finance_clean.csv"):
    if 2 <= int(r["period"][5:]) <= 11:
        amount = Decimal(r["revenue"]) - Decimal(r["expenses"])
        profit[r["fiscal_year"], "Company"] += amount
        if r["business_unit"] == "Stores":
            profit[r["fiscal_year"], "Stores"] += amount
for unit in ("Stores", "Company"):
    before, after = profit["FY2025", unit], profit["FY2026", unit]
    print(f"{unit} profit: FY2025 {before}, FY2026 {after}")

# 3. The correlation of weekly spend and weekly web sales, from its definition.
spend = defaultdict(float)
for r in rows("data/clean/campaigns_clean.csv"):
    spend[r["week_start"]] += float(r["spend"])
web = defaultdict(float)
for r in rows("data/clean/sales_export_clean.csv"):
    if r["channel"] == "Online" and r["returned"] == "False":
        day = dt.date.fromisoformat(r["transaction_date"])
        monday = (day - dt.timedelta(days=day.weekday())).isoformat()
        gross = int(r["quantity"]) * float(r["unit_price"])
        web[monday] += gross - float(r["discount_amount"])
weeks = sorted(spend)
x = [spend[w] for w in weeks]
y = [web[w] for w in weeks]
mx, my = sum(x) / len(x), sum(y) / len(y)
top = math.fsum((a - mx) * (b - my) for a, b in zip(x, y, strict=True))
spread_x = math.fsum((a - mx) ** 2 for a in x)
spread_y = math.fsum((b - my) ** 2 for b in y)
bottom = math.sqrt(spread_x * spread_y)
r_by_hand = top / bottom

table = weekly().dropna(subset=["ad_spend"])
r_pandas = table["ad_spend"].corr(table["web_sales"])
agree = math.isclose(r_by_hand, r_pandas)
print(f"Weeks: {len(weeks)} | r from the definition {r_by_hand:.6f} |"
      f" pandas {r_pandas:.6f} | agree: {agree}")  # fmt: skip
