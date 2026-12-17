def gross_margin(net_sales, cogs):
    """Return the gross margin as a proportion."""
    margin = (net_sales - cogs) / net_sales
    return margin


gross_margin(937.40, 439.60)  # the result is returned, but nothing keeps it
print(f"Gross margin: {margin:.1%}")  # `margin` existed only inside the function
