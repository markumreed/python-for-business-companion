# Net sales of Riverside's five audited transactions, March 1-3 (Chapter 2).
net_sales = {
    "T0002457": 141.00,
    "T0002458": 188.00,
    "T0002460": 107.00,
    "T0002504": 178.40,
    "T0002537": 323.00,
}


def amount_of(item):
    """Return the amount from a (transaction, amount) pair."""
    return item[1]


# key= names a function that sorted() calls on each item to decide the order.
for tid, amount in sorted(net_sales.items(), key=amount_of, reverse=True):
    print(tid, amount)

# The same idea with a lambda: a one-expression function written where it is used.
smallest = min(net_sales.items(), key=lambda item: item[1])
largest = max(net_sales, key=lambda tid: net_sales[tid])
print("Smallest:", smallest, "| largest:", largest)
