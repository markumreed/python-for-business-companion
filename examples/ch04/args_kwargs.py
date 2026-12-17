def total_amount(*amounts):
    """Return the sum of any number of amounts (they arrive as a tuple)."""
    total = 0.0
    for amount in amounts:
        total += amount
    return total


def describe_line(product, **details):
    """Return one line of text: the product, then any details passed by keyword."""
    text = product
    for name, value in details.items():  # details arrives as a dictionary
        text += f" | {name}: {value}"
    return text


print(total_amount(149.00, 36.00, 89.00, 49.00))
print(total_amount())
print(describe_line("Electric Kettle", store="S02", quantity=1, returned=False))
