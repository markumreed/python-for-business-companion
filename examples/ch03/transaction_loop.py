# Transaction T0002537 from Chapter 2, totaled with a loop instead of one term per line.
transaction = {
    "transaction_id": "T0002537",
    "date": "2026-03-03",
    "store_id": "S02",
    "customer_id": "C01723",
    "lines": [
        {"product": "Linen Duvet Cover Queen", "quantity": 1, "unit_price": 149.00,
         "discount": 0.00, "unit_cost": 52.00},
        {"product": "Fabric Bins (6)", "quantity": 1, "unit_price": 36.00,
         "discount": 0.00, "unit_cost": 17.50},
        {"product": "Dutch Oven 5.5 qt", "quantity": 1, "unit_price": 89.00,
         "discount": 0.00, "unit_cost": 38.00},
        {"product": "Electric Kettle", "quantity": 1, "unit_price": 49.00,
         "discount": 0.00, "unit_cost": 33.00},
    ],
}  # fmt: skip

net_sales = 0.0  # the accumulator starts at zero, once, before the loop
for line in transaction["lines"]:
    net_sales += line["quantity"] * line["unit_price"] - line["discount"]
print("Net sales:", net_sales)

# Looping through a dictionary: .items() gives each key with its value.
for key, value in transaction.items():
    if key != "lines":
        print(key, value)
