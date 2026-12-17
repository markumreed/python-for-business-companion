"""Appendix I (optional): semi and anti joins, merge_ordered, and merge_asof."""

import pandas as pd

sales = pd.read_csv("data/small/join_sales.csv")
products = pd.read_csv("data/small/join_products.csv")  # P017 appears twice

# Semi join: lines whose product is in the product table. isin keeps each line once;
# a merge would repeat L2 and L4, because P017 has two rows.
known = sales[sales["product_id"].isin(products["product_id"])]
merged = sales.merge(products, on="product_id")
print("semi join:", known["line_id"].tolist(), "| merge:", merged["line_id"].tolist())

# Anti joins: lines with no product, and products with no sale
no_product = ~sales["product_id"].isin(products["product_id"])
never_sold = ~products["product_id"].isin(sales["product_id"])
print("no product:", sales.loc[no_product, "line_id"].tolist())
print("never sold:", products.loc[never_sold, "product_id"].unique().tolist())

# merge_ordered: combine two date-ordered tables, filling gaps forward
prices = pd.DataFrame(
    {"date": pd.to_datetime(["2026-03-01", "2026-03-04"]), "list_price": [64.0, 59.0]}
)
days = pd.DataFrame({"date": pd.date_range("2026-03-01", periods=5, freq="D")})
print(pd.merge_ordered(days, prices, on="date", fill_method="ffill").to_string())

# merge_asof: for each sale, the most recent price on or before its date
order_dates = pd.to_datetime(["2026-02-28", "2026-03-02", "2026-03-05"])
orders = pd.DataFrame({"date": order_dates, "qty": [1, 2, 1]})
matched = pd.merge_asof(orders, prices, on="date")  # both sorted by date
print(matched.to_string())
