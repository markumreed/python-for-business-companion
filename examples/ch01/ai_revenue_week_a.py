# Illustrative AI response (constructed for teaching): the assistant's program,
# run on Jordan's lines for Riverside (S02), February 2-8, 2026.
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

revenue = {}
for line in sales:
    amount = line["quantity"] * line["unit_price"]
    revenue[line["product"]] = revenue.get(line["product"], 0) + amount

for product, total in sorted(revenue.items(), key=lambda item: item[1], reverse=True):
    print(f"{product:<24} ${total:>8.2f}")
