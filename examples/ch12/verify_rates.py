"""Recount every on-time group with the csv module and compare."""

import csv
from decimal import Decimal

from ops_data import delivered_shipments, rate_table

# Recount every group with the csv module: no pandas, no dates parsed.
with open("data/synthetic/orders.csv", newline="", encoding="utf-8") as f:
    level = {r["order_id"]: r["service_level"] for r in csv.DictReader(f)}
counts: dict[tuple[str, str], list[int]] = {}
with open("data/clean/shipments_clean.csv", newline="", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        if not r["delivered_date"]:
            continue  # in transit: neither on time nor late
        on_time = r["delivered_date"] <= r["promised_date"]  # ISO dates sort as text
        for key in ((r["supplier_id"], level[r["order_id"]]),
                    (r["supplier_id"], "all")):  # fmt: skip
            pair = counts.setdefault(key, [0, 0])
            pair[0] += on_time
            pair[1] += 1

# Compare with the pandas tables, count by count.
delivered = delivered_shipments()
by_level = rate_table(delivered, ["supplier_id", "service_level"])
overall = rate_table(delivered, "supplier_id")
failed = []
for (supplier, group), (on, n) in sorted(counts.items()):
    row = overall.loc[supplier] if group == "all" else by_level.loc[(supplier, group)]
    if (on, n) != (int(row["on_time"]), int(row["delivered"])):
        failed.append((supplier, group))
print("Groups checked:", len(counts), "| failed:", failed)
on, n = counts[("SUP03", "all")]
print(f"SUP03 overall: {on} / {n} = {Decimal(on) / n:.4f}")
