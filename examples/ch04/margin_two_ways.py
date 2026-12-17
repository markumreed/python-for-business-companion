# Why merchandising's March margin (56.8%) differed from finance's (48.6%).
import csv

from harborpoint_metrics import format_rate, gross_margin

# Two lines first: an Air Fryer 6 qt (price 119.00, cost 84.00) and a Utensil Set (6)
# (price 22.00, cost 6.80).
fryer, utensils = gross_margin(119.00, 84.00), gross_margin(22.00, 6.80)
print("Line margins:", format_rate(fryer), format_rate(utensils))
print("Average of the two:", format_rate((fryer + utensils) / 2))
print("Ratio of sums:", format_rate(gross_margin(119.00 + 22.00, 84.00 + 6.80)))

# Then every kept line at Riverside in March.
net_total, cogs_total, line_margins = 0.0, 0.0, []
with open("data/synthetic/sales_export.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        in_march = "2026-03-01" <= row["transaction_date"] <= "2026-03-31"
        if row["store_id"] != "S02" or not in_march or row["returned"] == "True":
            continue
        quantity = int(row["quantity"])
        net = quantity * float(row["unit_price"]) - float(row["discount_amount"])
        cogs = quantity * float(row["unit_cost"])
        net_total += net
        cogs_total += cogs
        line_margins.append(gross_margin(net, cogs))

print("Kept lines:", len(line_margins))
print("Average of line margins:", format_rate(sum(line_margins) / len(line_margins)))
print("Ratio of sums:", format_rate(gross_margin(net_total, cogs_total)))
