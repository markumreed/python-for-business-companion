# Illustrative AI response (constructed for teaching): the same program, unchanged,
# run on Jordan's lines for Riverside (S02), January 12-18, 2026.
sales = [
    {"product": "Ceramic Mug Set (4)", "quantity": 1, "unit_price": 24.00,
     "discount": 0.00, "returned": False},
    {"product": "Scented Candle Trio", "quantity": 2, "unit_price": 29.00,
     "discount": 0.00, "returned": False},
    {"product": "Cotton Sheet Set Queen", "quantity": 1, "unit_price": 89.00,
     "discount": 17.80, "returned": True},
    {"product": "Ceramic Mug Set (4)", "quantity": 1, "unit_price": 24.00,
     "discount": 0.00, "returned": False},
    {"product": "Ceramic Mug Set (4)", "quantity": 1, "unit_price": 24.00,
     "discount": 0.00, "returned": False},
    {"product": "Scented Candle Trio", "quantity": 2, "unit_price": 29.00,
     "discount": 0.00, "returned": False},
    {"product": "Cotton Sheet Set Queen", "quantity": 1, "unit_price": 89.00,
     "discount": 17.80, "returned": False},
]

revenue = {}
for line in sales:
    amount = line["quantity"] * line["unit_price"]
    revenue[line["product"]] = revenue.get(line["product"], 0) + amount

for product, total in sorted(revenue.items(), key=lambda item: item[1], reverse=True):
    print(f"{product:<24} ${total:>8.2f}")
