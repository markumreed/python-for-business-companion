"""An independent check of the cleaned figures with the csv module and Decimal. It
shares no code with pandas: the same rules, applied one row at a time."""

import csv
from decimal import Decimal

RENAMED = {"Bed & Bath": "Bedding & Bath"}
seen = set()
duplicates = voided = 0
lines = []
with open("data/raw/sales_export_raw.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        whole_row = tuple(row.values())
        if whole_row in seen:  # every value repeated: the same line again
            duplicates += 1
            continue
        seen.add(whole_row)
        if row["quantity"] == "0":
            voided += 1
            continue
        lines.append(row)

prices = {r["product_id"]: r["unit_price"] for r in lines if r["unit_price"] != ""}
recovered = 0
transactions = set()
net_by_category = {}
for row in lines:
    price = row["unit_price"]
    if price == "":
        price = prices[row["product_id"]]  # the product's one list price
        recovered += 1
    category = row["category"].strip().title()
    category = RENAMED.get(category, category)
    transactions.add(row["transaction_id"])
    if row["returned"] == "False":
        net = int(row["quantity"]) * Decimal(price) - Decimal(row["discount_amount"])
        net_by_category[category] = net_by_category.get(category, Decimal("0")) + net

print("Duplicates:", duplicates, "| voided:", voided, "| retained:", len(lines),
      "| prices recovered:", recovered)  # fmt: skip
print("Transactions:", len(transactions), "| categories:", len(net_by_category))
for category in sorted(net_by_category):
    print(f"  {category:<18}{net_by_category[category]:>12.2f}")
print(f"Net sales: {sum(net_by_category.values()):.2f}")
