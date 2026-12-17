"""An independent check of the pandas figures: the same counts and totals computed
with the csv module and Decimal (Chapters 2-4), sharing no code with pandas."""

import csv
from decimal import Decimal

lines, units = 0, 0
transactions, kept_transactions = set(), set()
net, cogs = Decimal("0"), Decimal("0")
with open("data/raw/sales_export_raw.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        in_march = row["transaction_date"].startswith("2026-03")
        if row["store_id"] != "S02" or not in_march:
            continue
        lines += 1
        units += int(row["quantity"])
        transactions.add(row["transaction_id"])
        if row["returned"] == "False":
            kept_transactions.add(row["transaction_id"])
            quantity = int(row["quantity"])
            net += quantity * Decimal(row["unit_price"])
            net -= Decimal(row["discount_amount"])
            cogs += quantity * Decimal(row["unit_cost"])
print("Lines:", lines, "| transactions:", len(transactions), "| units:", units)
print("Transactions with a kept line:", len(kept_transactions))
margin = round((net - cogs) / net, 4)
print("Kept net sales:", net, "| COGS:", cogs, "| margin:", margin)
