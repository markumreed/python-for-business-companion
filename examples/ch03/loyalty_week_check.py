# An independent check of loyalty_week.py: exact Decimal arithmetic, a different way of
# grouping lines, and the member receipts printed in order so they can be counted.
import csv
from decimal import Decimal

line_amounts = {}  # transaction ID -> list of line amounts
member = {}  # transaction ID -> True for a loyalty member
with open("data/synthetic/sales_export.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        in_week = "2026-03-16" <= row["transaction_date"] <= "2026-03-22"
        if row["store_id"] == "S01" and in_week:
            price = Decimal(row["unit_price"])
            amount = int(row["quantity"]) * price - Decimal(row["discount_amount"])
            tid = row["transaction_id"]
            if tid not in line_amounts:
                line_amounts[tid] = []
            line_amounts[tid].append(amount)
            member[tid] = row["customer_id"] != ""

member_receipts = []
for tid in line_amounts:
    if member[tid]:
        member_receipts.append(sum(line_amounts[tid]))
member_receipts = sorted(member_receipts)

print("Member receipts, lowest to highest:")
for start in range(0, len(member_receipts), 7):
    row_text = ""
    for amount in member_receipts[start : start + 7]:
        row_text += f"{amount:>9}"
    print(row_text)
print("Total:", sum(member_receipts), "| count:", len(member_receipts))
