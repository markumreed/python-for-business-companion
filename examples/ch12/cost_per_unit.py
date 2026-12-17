"""Shipping cost per shipment and per unit shipped, by supplier."""

import pandas as pd

shipments = pd.read_csv("data/clean/shipments_clean.csv")
orders = pd.read_csv("data/synthetic/orders.csv")
sales = pd.read_csv("data/synthetic/sales.csv")
products = pd.read_csv("data/clean/products_clean.csv")

# Units in each shipment: the order's lines for that supplier's products (returned
# lines were shipped too, so they count).
web = sales[sales["store_id"] == "WEB"].merge(
    products[["product_id", "supplier_id"]], on="product_id", validate="many_to_one")
units = web.groupby(["transaction_id", "supplier_id"])["quantity"].sum()
units = units.rename("units").reset_index()
shipped = shipments.merge(units, left_on=["order_id", "supplier_id"],
                          right_on=["transaction_id", "supplier_id"], how="left",
                          validate="one_to_one")  # fmt: skip
assert shipped["units"].notna().all()
shipped = shipped.merge(orders[["order_id", "service_level"]], on="order_id",
                        validate="many_to_one")  # fmt: skip
table = shipped.groupby("supplier_id").agg(
    shipments=("shipment_id", "count"), units=("units", "sum"),
    cost=("shipping_cost", "sum"),
    priority=("service_level", lambda s: (s == "Priority").mean()))  # fmt: skip
table["per_shipment"] = table["cost"] / table["shipments"]
table["per_unit"] = table["cost"] / table["units"]
print(table.round(2).to_string())
print(f"All: {table['shipments'].sum()} shipments, {table['units'].sum()} units,"
      f" ${table['cost'].sum():,.2f}")  # fmt: skip
by_level = shipped.groupby("service_level")["shipping_cost"].mean()
print("Mean cost per shipment:", by_level.round(2).to_dict())
