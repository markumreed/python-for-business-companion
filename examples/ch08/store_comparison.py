"""Compare stores on totals, and on measures that allow for size and trading time."""

import pandas as pd

from sales_lines import sales_lines

lines = sales_lines()
stores_file = pd.read_csv("data/synthetic/stores.csv").set_index("store_id")
stores = lines.groupby("store_id").agg(
    net_sales=("net_sales", "sum"),
    gross_profit=("gross_profit", "sum"),
    costed_net_sales=("costed_net_sales", "sum"),
    transactions=("transaction_id", "nunique"),
    days=("transaction_date", "nunique"),  # days with at least one sale
)
stores["type"] = stores.index.map(stores_file["store_type"])
stores["margin"] = stores["gross_profit"] / stores["costed_net_sales"]
stores["atv"] = stores["net_sales"] / stores["transactions"]
stores["net_per_day"] = stores["net_sales"] / stores["days"]

shown = ["type", "net_sales", "days", "net_per_day", "atv", "margin"]
print(stores[shown].sort_values("net_sales", ascending=False).round(
    {"net_sales": 0, "net_per_day": 0, "atv": 2, "margin": 3}).to_string())  # fmt: skip
print()
print("Canyon Gate opened:", stores_file.loc["S08", "opened_date"])
