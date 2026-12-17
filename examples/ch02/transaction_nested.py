# Transaction T0002537 (Riverside, March 3, 2026): a dictionary holding a list of lines.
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
}

lines = transaction["lines"]
print(len(lines), "lines")
print(lines[2]["product"], lines[2]["unit_price"])

# One term per line. Chapter 3 replaces this with a loop.
net_sales = (
    lines[0]["quantity"] * lines[0]["unit_price"] - lines[0]["discount"]
    + lines[1]["quantity"] * lines[1]["unit_price"] - lines[1]["discount"]
    + lines[2]["quantity"] * lines[2]["unit_price"] - lines[2]["discount"]
    + lines[3]["quantity"] * lines[3]["unit_price"] - lines[3]["discount"]
)  # fmt: skip
print("Net sales:", net_sales)
