"""Chapter 14's shared loading: the repaired finance report, the sales lines, and one
row per week of advertising spend and net sales."""

import pandas as pd

UNITS = ["Stores", "E-commerce", "Marketplace"]
COLORS = {"Stores": "#257de0", "E-commerce": "#f47230", "Marketplace": "#00b894"}


def load_finance(folder: str = "data") -> pd.DataFrame:
    """One row per business unit and month, in thousands of dollars, in time order."""
    finance = pd.read_csv(folder + "/clean/finance_clean.csv")
    finance["month"] = pd.to_datetime(finance["period"], format="%Y-%m")
    finance["profit"] = finance["revenue"] - finance["expenses"]
    return finance.sort_values(["month", "business_unit"], ignore_index=True)


def sales_lines(folder: str = "data") -> pd.DataFrame:
    """The cleaned sales export with dates parsed and each line's net sales (USD)."""
    lines = pd.read_csv(folder + "/clean/sales_export_clean.csv",
                        parse_dates=["transaction_date"])  # fmt: skip
    after_discount = lines["quantity"] * lines["unit_price"] - lines["discount_amount"]
    lines["net_sales"] = after_discount.where(~lines["returned"], 0.0)
    lines["business_unit"] = lines["channel"].map({"Store": "Stores",
                                                   "Online": "E-commerce"})  # fmt: skip
    return lines


def weekly(folder: str = "data") -> pd.DataFrame:
    """One row per Monday-to-Sunday week: days with sales, net sales by unit, and the
    week's total advertising spend. Weeks without a campaign row have no spend."""
    lines = sales_lines(folder)
    lines["week_start"] = lines["transaction_date"].dt.to_period("W-SUN").dt.start_time
    sales = lines.pivot_table(index="week_start", columns="business_unit",
                              values="net_sales", aggfunc="sum")  # fmt: skip
    days = lines.groupby("week_start")["transaction_date"].nunique().rename("days")
    campaigns = pd.read_csv(folder + "/clean/campaigns_clean.csv",
                            parse_dates=["week_start"])  # fmt: skip
    spend = campaigns.groupby("week_start")["spend"].sum().rename("ad_spend")
    table = pd.concat([days, sales[["E-commerce", "Stores"]], spend], axis=1)
    table.columns = ["days", "web_sales", "store_sales", "ad_spend"]
    return table
