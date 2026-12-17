def show_margin(net_sales, cogs):
    """Print the gross margin (and return nothing)."""
    print(f"Gross margin: {(net_sales - cogs) / net_sales:.1%}")


margin = show_margin(937.40, 439.60)
if margin > 0.50:
    print("Above the 50% target")
