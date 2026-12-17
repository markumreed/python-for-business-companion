"""Chapter 13's shared loading: the repaired finance report and the sales lines."""

import pandas as pd

UNITS = ["Stores", "E-commerce", "Marketplace"]
COLORS = {"Stores": "#257de0", "E-commerce": "#f47230", "Marketplace": "#00b894"}


def load_finance(folder: str = "data") -> pd.DataFrame:
    """One row per business unit and month, in thousands of dollars, in time order."""
    finance = pd.read_csv(folder + "/clean/finance_clean.csv")
    finance["month"] = pd.to_datetime(finance["period"], format="%Y-%m")
    finance["profit"] = finance["revenue"] - finance["expenses"]
    finance["margin"] = finance["profit"] / finance["revenue"]
    return finance.sort_values(["month", "business_unit"], ignore_index=True)


def monthly(finance: pd.DataFrame, column: str) -> pd.DataFrame:
    """One column per business unit, one row per month: a missing month stays NaN."""
    return finance.pivot(index="month", columns="business_unit", values=column)[UNITS]


def sales_lines(folder: str = "data") -> pd.DataFrame:
    """The cleaned sales export with dates parsed and each line's net sales (USD)."""
    lines = pd.read_csv(folder + "/clean/sales_export_clean.csv",
                        parse_dates=["transaction_date"])  # fmt: skip
    after_discount = lines["quantity"] * lines["unit_price"] - lines["discount_amount"]
    lines["net_sales"] = after_discount.where(~lines["returned"], 0.0)
    lines["business_unit"] = lines["channel"].map({"Store": "Stores",
                                                   "Online": "E-commerce"})  # fmt: skip
    return lines
