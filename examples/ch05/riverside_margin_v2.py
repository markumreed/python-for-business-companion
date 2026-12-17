# %% [markdown]
# Riverside gross margin, March 2026 (copy "v2", as saved in the shared folder)

# %%
import csv

from harborpoint_metrics import format_rate, gross_margin

# %%
lines = []
with open("data/synthetic/sales_export.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        in_march = "2026-03-01" <= row["transaction_date"] <= "2026-03-31"
        if row["store_id"] == "S02" and in_march:
            lines.append(row)
print("Lines:", len(lines))

# %%
net_total, cogs_total = 0.0, 0.0
for row in lines:
    quantity = int(row["quantity"])
    net_total += quantity * float(row["unit_price"]) - float(row["discount_amount"])
    cogs_total += quantity * float(row["unit_cost"])
print("Gross margin:", format_rate(gross_margin(net_total, cogs_total)))

# %%
kept = []
for row in lines:
    if row["returned"] == "False":
        kept.append(row)
print("Returned lines removed:", len(lines) - len(kept), "| kept:", len(kept))
lines = kept
