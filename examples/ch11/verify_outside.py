"""The supplier fact sheet computed again with the csv module and Decimal."""

import csv
from collections import defaultdict
from decimal import Decimal


def rows(path: str) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


supplier_of = {r["product_id"]: r["supplier_id"]
               for r in rows("data/clean/products_clean.csv")}  # fmt: skip
net = defaultdict(Decimal)
for r in rows("data/synthetic/sales.csv"):
    if r["store_id"] == "WEB" and r["returned"] == "False":
        amount = int(r["quantity"]) * Decimal(r["unit_price"])
        net[supplier_of[r["product_id"]]] += amount - Decimal(r["discount_amount"])

count, cost = defaultdict(int), defaultdict(Decimal)
for r in rows("data/clean/shipments_clean.csv"):
    count[r["supplier_id"]] += 1
    cost[r["supplier_id"]] += Decimal(r["shipping_cost"])

for supplier in sorted(count):
    per_100 = (cost[supplier] / net[supplier] * 100).quantize(Decimal("0.01"))
    print(supplier, count[supplier], cost[supplier], net[supplier], per_100)
print("Totals:", sum(count.values()), sum(cost.values()), sum(net.values()))
