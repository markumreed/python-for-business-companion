# Illustrative AI response (constructed for teaching). It has defects: see the text.
import csv

count = 0
with open("data/synthetic/sales_export.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        in_week = "2026-03-16" <= row["transaction_date"] <= "2026-03-22"
        if row["store_id"] == "S01" and in_week:
            total = 0
            price = float(row["unit_price"])
            total += int(row["quantity"]) * price - float(row["discount_amount"])
            if total > 100:
                count += 1

print("Customers who qualify for the loyalty discount:", count)
