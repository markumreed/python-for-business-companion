# Riverside's March gross margin by category, computed with the shared functions.
import csv

from harborpoint_metrics import format_rate, gross_margin, line_net_sales

totals = {}  # category -> [net sales, cost of goods sold], kept lines only
with open("data/synthetic/sales_export.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        in_march = "2026-03-01" <= row["transaction_date"] <= "2026-03-31"
        if row["store_id"] != "S02" or not in_march or row["returned"] == "True":
            continue
        quantity = int(row["quantity"])
        price = float(row["unit_price"])
        net = line_net_sales(quantity, price, float(row["discount_amount"]))
        if row["category"] not in totals:
            totals[row["category"]] = [0.0, 0.0]
        totals[row["category"]][0] += net
        totals[row["category"]][1] += quantity * float(row["unit_cost"])

store_net, store_cogs = 0.0, 0.0
for category in sorted(totals):
    net, cogs = totals[category]
    store_net += net
    store_cogs += cogs
    print(f"{category:<17} ${net:>9,.2f} {format_rate(gross_margin(net, cogs)):>6}")
margin = gross_margin(store_net, store_cogs)
print(f"{'All categories':<17} ${store_net:>9,.2f} {format_rate(margin):>6}")
