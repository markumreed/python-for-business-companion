# The corrected program: net sales = quantity * unit price - discount, for lines
# that were not returned. Data: Riverside (S02), February 2-8, 2026.
sales = [
    {"product": "Cotton Sheet Set Queen", "quantity": 3, "unit_price": 89.00,
     "discount": 0.00, "returned": False},
    {"product": "Ceramic Mug Set (4)", "quantity": 1, "unit_price": 24.00,
     "discount": 0.00, "returned": False},
    {"product": "Ceramic Mug Set (4)", "quantity": 3, "unit_price": 24.00,
     "discount": 0.00, "returned": False},
    {"product": "Scented Candle Trio", "quantity": 1, "unit_price": 29.00,
     "discount": 0.00, "returned": False},
    {"product": "Cotton Sheet Set Queen", "quantity": 1, "unit_price": 89.00,
     "discount": 0.00, "returned": False},
    {"product": "Ceramic Mug Set (4)", "quantity": 1, "unit_price": 24.00,
     "discount": 0.00, "returned": False},
    {"product": "Scented Candle Trio", "quantity": 1, "unit_price": 29.00,
     "discount": 0.00, "returned": False},
    {"product": "Scented Candle Trio", "quantity": 1, "unit_price": 29.00,
     "discount": 0.00, "returned": False},
]

net_sales = {}
for line in sales:
    if line["returned"]:
        continue  # a returned line adds nothing to net sales
    amount = line["quantity"] * line["unit_price"] - line["discount"]
    net_sales[line["product"]] = net_sales.get(line["product"], 0) + amount

for product, total in sorted(net_sales.items(), key=lambda item: item[1], reverse=True):
    print(f"{product:<24} ${total:>8.2f}")
