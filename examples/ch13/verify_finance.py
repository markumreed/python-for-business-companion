"""Recompute the fiscal-year figures from the raw files with csv and Decimal only."""

import csv
import datetime as dt
from collections import defaultdict
from decimal import Decimal

from finance_data import load_finance

with open("data/raw/finance_raw.csv", newline="") as f:
    rows = list(csv.DictReader(f))
with open("data/raw/finance_correction_2026-10.csv", newline="") as f:
    rows += list(csv.DictReader(f))

totals = defaultdict(lambda: [Decimal("0"), Decimal("0"), 0])
for row in rows:
    text = row["period"]
    if text[:4].isdigit():
        month = dt.datetime.strptime(text, "%Y-%m")
        scale = Decimal("1")
    else:  # the settlement system: "Jul-2026", amounts in dollars
        month = dt.datetime.strptime(text, "%b-%Y")
        scale = Decimal("1000")
    if not 2 <= month.month <= 11:
        continue  # equivalent periods: February to November only
    key = (row["fiscal_year"], row["business_unit"])
    totals[key][0] += Decimal(row["revenue"]) / scale
    totals[key][1] += (Decimal(row["revenue"]) - Decimal(row["expenses"])) / scale
    totals[key][2] += 1

finance = load_finance()
same = finance[finance["month"].dt.month.between(2, 11)]
pandas_totals = same.groupby(["fiscal_year", "business_unit"]).agg(
    revenue=("revenue", "sum"), profit=("profit", "sum"), months=("period", "count"))
agree = True
for (year, unit), (revenue, profit, months) in sorted(totals.items()):
    p = pandas_totals.loc[(year, unit)]
    ok = (abs(float(revenue) - p["revenue"]) < 0.005
          and abs(float(profit) - p["profit"]) < 0.005 and months == p["months"])
    agree = agree and ok
    tenth = Decimal("0.1")
    print(f"{year} {unit:<12} months {months:>2} revenue {revenue.quantize(tenth):>7}"
          f" profit {profit.quantize(tenth):>6} | pandas agrees: {ok}")  # fmt: skip
print("All agree:", agree)
