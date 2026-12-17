# Which loyalty purchases at Harbor Square, March 16-22, 2026, would have earned the
# spring loyalty discount? Claire's rule: a member's receipt total after discounts is
# $100 or more. The register applies it at checkout, so a later return does not count.
import csv

store = "S01"
first_day = "2026-03-16"
last_day = "2026-03-22"

receipts = {}  # transaction ID -> receipt total
customers = {}  # transaction ID -> customer ID ("" if the shopper is not a member)
lines_read = 0
with open("data/synthetic/sales_export.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        if row["store_id"] != store:
            continue
        if not first_day <= row["transaction_date"] <= last_day:
            continue
        lines_read += 1
        tid = row["transaction_id"]
        quantity = int(row["quantity"])
        amount = quantity * float(row["unit_price"]) - float(row["discount_amount"])
        if tid not in receipts:
            receipts[tid] = 0.0
        receipts[tid] += amount
        customers[tid] = row["customer_id"]

member_totals = []
loop_total = 0.0
more_than = 0
at_least = 0
qualifying_members = set()
exactly_100 = []
for tid, total in receipts.items():
    if customers[tid] == "":
        continue  # not a loyalty member: the discount does not apply
    total = round(total, 2)  # compare cents, not floating-point leftovers
    member_totals.append(total)
    loop_total += total
    if total > 100:
        more_than += 1
    if total >= 100:
        at_least += 1
        qualifying_members.add(customers[tid])
    if total == 100:
        exactly_100.append(tid)

print("Lines read:", lines_read)
print("Transactions:", len(receipts), "| by loyalty members:", len(member_totals))
print(f"Member receipts: loop ${loop_total:,.2f} | sum() ${sum(member_totals):,.2f}")
print('Qualify if "more than $100":', more_than)
print('Qualify if "$100 or more":', at_least)
print("Members with a qualifying purchase:", len(qualifying_members))
print("Exactly $100.00:", exactly_100)
