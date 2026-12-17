"""Riverside's gross margin for March 2026, reproducible from a clean start.

Data: data/synthetic/sales_export.csv (synthetic sales export, dataset v1.0).
Definition: the data dictionary's gross margin, (net sales - COGS) / net sales, a ratio
of sums over kept lines (returned lines left out).
Reproduce: run this file from its folder, or restart the runtime and run all cells.
"""

import csv
import sys

from harborpoint_metrics import format_rate, gross_margin, line_net_sales

DATA_FILE = "data/synthetic/sales_export.csv"
STORE, FIRST_DAY, LAST_DAY = "S02", "2026-03-01", "2026-03-31"

lines, returned = 0, 0
net_total, cogs_total = 0.0, 0.0
with open(DATA_FILE, newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        in_period = FIRST_DAY <= row["transaction_date"] <= LAST_DAY
        if row["store_id"] != STORE or not in_period:
            continue
        lines += 1
        if row["returned"] == "True":
            returned += 1
            continue
        quantity = int(row["quantity"])
        price, discount = float(row["unit_price"]), float(row["discount_amount"])
        net_total += line_net_sales(quantity, price, discount)
        cogs_total += quantity * float(row["unit_cost"])

print(f"Python {sys.version_info.major}.{sys.version_info.minor} | data: {DATA_FILE}")
period = f"{FIRST_DAY} to {LAST_DAY}"
print(f"{STORE}, {period}: {lines} lines, {returned} returned left out")
print(f"Net sales ${net_total:,.2f} | COGS ${cogs_total:,.2f}")
print("Gross margin:", format_rate(gross_margin(net_total, cogs_total)))
