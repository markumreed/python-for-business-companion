# The "FINAL_fixed" cells in the order the analyst ran them on April 8, including the
# cell that was deleted afterward. Reconstructed from the analyst's description.

# %% Cell 1
import csv

from harborpoint_metrics import format_rate, gross_margin

# %% Cell 2
lines = []
with open("data/synthetic/sales_export.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        in_march = "2026-03-01" <= row["transaction_date"] <= "2026-03-31"
        if row["store_id"] == "S02" and in_march:
            lines.append(row)
print("Lines:", len(lines))

# %% The deleted cell: it ran, then was removed while tidying the notebook
kept = []
for row in lines:
    if row["returned"] == "False":
        kept.append(row)

# %% Cell 3
net_total, cogs_total = 0.0, 0.0
for row in kept:
    quantity = int(row["quantity"])
    net_total += quantity * float(row["unit_price"]) - float(row["discount_amount"])
    cogs_total += quantity * float(row["unit_cost"])
print("Gross margin:", format_rate(gross_margin(net_total, cogs_total)))
