def show_margin(net_sales, cogs):
    """Print the gross margin. It returns nothing, so its result cannot be used."""
    print(f"Gross margin: {(net_sales - cogs) / net_sales:.1%}")


def gross_margin(net_sales, cogs):
    """Return the gross margin as a proportion."""
    return (net_sales - cogs) / net_sales


# Riverside's five audited transactions, March 1-3 (Chapter 2).
printed = show_margin(937.40, 439.60)
returned = gross_margin(937.40, 439.60)
print("show_margin gave back:", printed)
print("gross_margin gave back:", returned)
print("Above a 50% target?", returned > 0.50)
