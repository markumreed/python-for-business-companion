# The transaction and customer columns of the five-transaction printout, one entry per
# line, in the printout's order. None marks a guest purchase.
transaction_ids = [
    "T0002457", "T0002457",
    "T0002458", "T0002458", "T0002458",
    "T0002460", "T0002460", "T0002460",
    "T0002504", "T0002504",
    "T0002537", "T0002537", "T0002537", "T0002537",
]  # fmt: skip
customer_ids = [
    "C02631", "C02631",
    None, None, None,
    None, None, None,
    "C02357", "C02357",
    "C01723", "C01723", "C01723", "C01723",
]  # fmt: skip

print("Lines:", len(transaction_ids))
print("Transactions:", len(set(transaction_ids)))
distinct_customers = set(customer_ids)
print("Distinct customer values:", len(distinct_customers))
print("Includes None:", None in distinct_customers)
print("Loyalty members:", len(distinct_customers - {None}))
print("Guest lines:", customer_ids.count(None))

# A tuple as a key: net sales by (store, date).
daily_net_sales = {
    ("S02", "2026-03-01"): 141.00 + 188.00 + 107.00,
    ("S02", "2026-03-02"): 178.40,
    ("S02", "2026-03-03"): 323.00,
}
print(daily_net_sales[("S02", "2026-03-01")])
