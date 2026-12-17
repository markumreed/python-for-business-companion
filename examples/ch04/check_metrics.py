"""Known-input tests for harborpoint_metrics: normal, boundary, and invalid cases.

Every expected value was worked out before the functions ran: by hand, from the data
dictionary's definitions, or from Chapter 2's Decimal audit. If any assertion fails,
the program stops with an AssertionError naming the case.
"""

from harborpoint_metrics import (
    affiliate_commission,
    conversion_rate,
    format_rate,
    gross_margin,
    line_net_sales,
    on_time_rate,
    shipment_status,
)


def raises_value_error(function, *args):
    """Return True if calling function with these arguments raises ValueError."""
    try:
        function(*args)
    except ValueError:
        return True
    return False


# Net sales of one line
assert line_net_sales(1, 119.00) == 119.00, "default discount of 0"
assert round(line_net_sales(3, 22.00, 6.60), 2) == 59.40, "with a discount"
assert raises_value_error(line_net_sales, 0, 22.00), "no units"
assert raises_value_error(line_net_sales, -1, 22.00), "negative quantity"

# Gross margin
assert round(gross_margin(937.40, 439.60), 3) == 0.531, "Chapter 2 audit: 53.1%"
assert gross_margin(100.00, 100.00) == 0.0, "sold at cost"
assert gross_margin(80.00, 100.00) == -0.25, "sold below cost: negative, still valid"
assert gross_margin(0.00, 0.00) is None, "no sales: not defined"
assert raises_value_error(gross_margin, -120.00, 40.00), "negative net sales"
assert raises_value_error(gross_margin, 100.00, None), "missing cost"

# Conversion rate
assert round(conversion_rate(97, 4347), 4) == 0.0223, "Email, March"
assert conversion_rate(0, 50) == 0.0, "clicks but no conversions"
assert conversion_rate(0, 0) is None, "no clicks: not defined"
assert raises_value_error(conversion_rate, -1, 10), "negative count"

# On-time delivery rate
assert round(on_time_rate(136, 152), 3) == 0.895, "week of March 23"
assert on_time_rate(10, 10) == 1.0, "all on time"
assert on_time_rate(0, 0) is None, "nothing delivered: not defined"
assert raises_value_error(on_time_rate, 11, 10), "more on time than delivered"

# Proposed affiliate commission: 8% up to $2,000, 12% above
assert affiliate_commission(1000.00) == 80.00, "below the tier"
assert affiliate_commission(2000.00) == 160.00, "at the tier"
assert affiliate_commission(2000.01) == 160.00, "one cent above the tier"
assert affiliate_commission(2500.00) == 220.00, "160 + 12% of 500"
assert raises_value_error(affiliate_commission, -1.00), "negative revenue"

# Shipment status (Chapter 3's decision table) and display
assert shipment_status("2026-03-29", "2026-03-29", "2026-03-30") == "on time"
assert shipment_status("2026-03-29", "2026-04-03", "2026-04-06") == "late"
assert shipment_status("2026-03-29", None, "2026-03-30") == "overdue"
assert shipment_status("2026-03-30", None, "2026-03-30") == "in transit"
assert format_rate(None) == "n/a" and format_rate(0.4863) == "48.6%"

print("All known-input checks passed.")
