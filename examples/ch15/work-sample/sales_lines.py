"""HarborPoint's line-level sales measures, defined once (see the data dictionary)."""

import pandas as pd


def sales_lines(path: str = "data/clean/sales_export_clean.csv") -> pd.DataFrame:
    """Read the cleaned export and add each line's net sales, COGS, and gross profit.

    A returned line stays in the table, since it is still a line of its transaction,
    but it has no net sales and no COGS. A line with no unit cost (the new product
    P058) has net sales, but its COGS and gross profit stay missing, so every margin
    leaves it out: costed_net_sales is the net sales of the lines with a known cost.
    """
    lines = pd.read_csv(path)
    kept = ~lines["returned"]
    after_discount = lines["quantity"] * lines["unit_price"] - lines["discount_amount"]
    lines["net_sales"] = after_discount.where(kept, 0.0)
    lines["cogs"] = (lines["quantity"] * lines["unit_cost"]).where(kept, 0.0)
    lines["gross_profit"] = lines["net_sales"] - lines["cogs"]
    lines["costed_net_sales"] = lines["net_sales"].where(lines["unit_cost"].notna())
    return lines
