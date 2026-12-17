"""An assistant's supplier summary (constructed for teaching), run on the raw files."""

import pandas as pd

sales = pd.read_csv("data/synthetic/sales.csv")
products = pd.read_csv("data/raw/products_raw.csv")
shipments = pd.read_csv("data/raw/shipments_raw.csv")
suppliers = pd.read_csv("data/synthetic/suppliers.csv")

# Join sales lines to products, shipments, and suppliers on their shared keys.
online = sales[sales["store_id"] == "WEB"]
df = online.merge(products[["product_id", "category"]], on="product_id")
df = df.merge(shipments, left_on="transaction_id", right_on="order_id")
df = df.merge(suppliers, on="supplier_id")

# Net sales exclude returned lines (data dictionary).
df["net_sales"] = df["quantity"] * df["unit_price"] - df["discount_amount"]
df.loc[df["returned"], "net_sales"] = 0

summary = df.groupby("supplier_name").agg(
    shipments=("shipment_id", "count"),
    shipping_cost=("shipping_cost", "sum"),
    net_sales=("net_sales", "sum"),
)
print(summary.round(2).to_string())
print(summary.sum().round(2).to_string())
