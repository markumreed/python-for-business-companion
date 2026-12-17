def receipt_total(amounts):
    """Return the sum of a receipt's line amounts."""
    running = 0.0  # a local variable: it exists only while the function runs
    for amount in amounts:
        running += amount
    return running


running = 500.00  # a different variable that happens to have the same name
print(receipt_total([149.00, 36.00, 89.00, 49.00]))  # T0002537 (Chapter 2)
print(running)
