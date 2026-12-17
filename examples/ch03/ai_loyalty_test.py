# Seven constructed test lines (not HarborPoint records) forming six receipts. Worked
# out by hand under "$100 or more" for members: T2, T3, and T5 qualify; T4 is a guest.
test_rows = [
    {"transaction_id": "T1", "customer_id": "C1", "quantity": "1",
     "unit_price": "99.99", "discount_amount": "0.00"},
    {"transaction_id": "T2", "customer_id": "C2", "quantity": "1",
     "unit_price": "100.00", "discount_amount": "0.00"},
    {"transaction_id": "T3", "customer_id": "C3", "quantity": "1",
     "unit_price": "100.01", "discount_amount": "0.00"},
    {"transaction_id": "T4", "customer_id": "", "quantity": "1",
     "unit_price": "150.00", "discount_amount": "0.00"},
    {"transaction_id": "T5", "customer_id": "C5", "quantity": "1",
     "unit_price": "60.00", "discount_amount": "0.00"},
    {"transaction_id": "T5", "customer_id": "C5", "quantity": "1",
     "unit_price": "45.00", "discount_amount": "0.00"},
    {"transaction_id": "T6", "customer_id": "C6", "quantity": "2",
     "unit_price": "55.00", "discount_amount": "11.00"},
]  # fmt: skip

# The assistant's loop, pointed at the test rows instead of the file.
count = 0
counted = []  # added to see what the loop counts
for row in test_rows:
    total = 0
    price = float(row["unit_price"])
    total += int(row["quantity"]) * price - float(row["discount_amount"])
    if total > 100:
        count += 1
        counted.append(row["transaction_id"])
print("Assistant's loop:", count, counted)

# loyalty_week.py's method on the same rows.
receipts = {}
customers = {}
for row in test_rows:
    tid = row["transaction_id"]
    quantity = int(row["quantity"])
    amount = quantity * float(row["unit_price"]) - float(row["discount_amount"])
    if tid not in receipts:
        receipts[tid] = 0.0
    receipts[tid] += amount
    customers[tid] = row["customer_id"]
qualifying = []
for tid, total in receipts.items():
    if customers[tid] != "" and round(total, 2) >= 100:
        qualifying.append(tid)
print("Corrected loop:", len(qualifying), qualifying)
