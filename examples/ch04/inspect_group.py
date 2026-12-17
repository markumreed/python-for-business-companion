# Inspect the one group that failed: Saltmarsh Linens (SUP06), Priority, March 23-29.
import csv

service = {}
with open("data/synthetic/orders.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        service[row["order_id"]] = row["service_level"]

with open("data/synthetic/shipments.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        in_week = "2026-03-23" <= row["promised_date"] <= "2026-03-29"
        priority = service[row["order_id"]] == "Priority"
        if in_week and priority and row["supplier_id"] == "SUP06":
            print(row["shipment_id"], "shipped", row["ship_date"],
                  "promised", row["promised_date"],
                  "delivered", row["delivered_date"])  # fmt: skip
