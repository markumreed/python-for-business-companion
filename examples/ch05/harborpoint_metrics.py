"""HarborPoint's shared business calculations, written once and tested.

Each function follows the data dictionary's definition. Rates are returned as
proportions (0.486, not 48.6); format_rate turns one into text for a report. When a
rate's denominator is zero the rate is not defined, so these functions return None for
it, never 0.
"""


def line_net_sales(quantity, unit_price, discount_amount=0.0):
    """Return one kept line's net sales: quantity times unit price, less the discount.

    Raise ValueError if quantity is not positive or an amount is negative.
    """
    if quantity <= 0:
        raise ValueError(f"quantity must be positive, got {quantity}")
    if unit_price < 0 or discount_amount < 0:
        raise ValueError("unit_price and discount_amount cannot be negative")
    return quantity * unit_price - discount_amount


def gross_margin(net_sales, cogs):
    """Return gross margin as a proportion: (net sales - COGS) / net sales.

    Pass totals for the whole group, never an average of line margins. Return None
    when net_sales is 0 (no sales, so no margin). Raise ValueError if an amount is
    missing (None) or negative.
    """
    if net_sales is None or cogs is None:
        raise ValueError("net_sales and cogs are both required")
    if net_sales < 0 or cogs < 0:
        raise ValueError("net_sales and cogs cannot be negative")
    if net_sales == 0:
        return None
    return (net_sales - cogs) / net_sales


def conversion_rate(conversions, clicks):
    """Return conversions / clicks as a proportion, or None when there were no clicks.

    Raise ValueError if either count is negative.
    """
    if conversions < 0 or clicks < 0:
        raise ValueError("conversions and clicks cannot be negative")
    if clicks == 0:
        return None
    return conversions / clicks


def on_time_rate(on_time, delivered):
    """Return the share of delivered shipments that arrived on time, as a proportion.

    The denominator is delivered shipments only: a shipment not yet delivered is
    neither on time nor late. Return None when nothing has been delivered. Raise
    ValueError if on_time is negative or larger than delivered.
    """
    if on_time < 0 or on_time > delivered:
        raise ValueError(f"{on_time} on time out of {delivered} delivered")
    if delivered == 0:
        return None
    return on_time / delivered


def affiliate_commission(revenue, base_rate=0.08, bonus_rate=0.12, tier=2000.00):
    """Return a week's commission, in dollars, under the proposed partner agreement.

    The base rate applies to attributed revenue up to the tier, and the bonus rate
    only to the revenue above it. Rounded to cents. Raise ValueError if revenue is
    negative.
    """
    if revenue < 0:
        raise ValueError(f"revenue cannot be negative, got {revenue}")
    if revenue <= tier:
        commission = revenue * base_rate
    else:
        commission = tier * base_rate + (revenue - tier) * bonus_rate
    return round(commission, 2)


def shipment_status(promised, delivered, report_date):
    """Return "on time", "late", "overdue", or "in transit" for one shipment.

    Dates are YYYY-MM-DD text; delivered is None until a delivery is recorded.
    """
    if delivered is not None:
        if delivered <= promised:
            return "on time"
        return "late"
    if promised < report_date:
        return "overdue"
    return "in transit"


def format_rate(rate):
    """Return a proportion as percentage text, such as "48.6%", or "n/a" for None."""
    if rate is None:
        return "n/a"
    return f"{rate:.1%}"
