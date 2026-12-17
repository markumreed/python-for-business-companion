# Chapter 2's audit, read from the file instead of typed by hand.
import csv

with open("data/small/sales_sample.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

first = rows[0]
print(len(rows), "rows; the first is", first["line_id"], first["product_name"])
print(repr(first["quantity"]), repr(first["unit_price"]), repr(first["returned"]))

net_sales = 0.0
for row in rows:
    if row["returned"] == "True":  # the file holds text, so compare with text
        continue
    quantity = int(row["quantity"])
    net_sales += quantity * float(row["unit_price"]) - float(row["discount_amount"])
print("Net sales:", round(net_sales, 2))
