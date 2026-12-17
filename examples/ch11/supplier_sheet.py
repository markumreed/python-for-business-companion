"""One row per supplier: what its shipments cost and what its products sold online."""

import pandas as pd

lines = pd.read_csv("data/synthetic/sales.csv")
products = pd.read_csv("data/clean/products_clean.csv")
shipments = pd.read_csv("data/clean/shipments_clean.csv")
suppliers = pd.read_csv("data/synthetic/suppliers.csv")

web = lines[lines["store_id"] == "WEB"].copy()
after_discount = web["quantity"] * web["unit_price"] - web["discount_amount"]
web["net_sales"] = after_discount.where(~web["returned"], 0.0)
web = web.merge(products[["product_id", "supplier_id"]], on="product_id",
                how="left", validate="many_to_one")  # fmt: skip

# Two summaries indexed by supplier_id, joined on that index.
shipped = shipments.groupby("supplier_id").agg(
    shipments=("shipment_id", "count"),
    orders=("order_id", "nunique"),
    shipping_cost=("shipping_cost", "sum"),
)
sold = web.groupby("supplier_id").agg(net_sales=("net_sales", "sum"))
sheet = shipped.join(sold, how="outer", validate="one_to_one")
sheet["per_shipment"] = sheet["shipping_cost"] / sheet["shipments"]
sheet["per_100_sales"] = sheet["shipping_cost"] / sheet["net_sales"] * 100
print(sheet.round(2).to_string())

distinct = shipments["order_id"].nunique()
print(f"Orders summed over suppliers: {sheet['orders'].sum():,} | "
      f"distinct orders: {distinct:,}")  # fmt: skip
print(f"Shipping cost: ${sheet['shipping_cost'].sum():,.2f} "
      f"(file: ${shipments['shipping_cost'].sum():,.2f})")  # fmt: skip
print(f"Net sales: ${sheet['net_sales'].sum():,.2f} "
      f"(all online lines: ${web['net_sales'].sum():,.2f})")  # fmt: skip

names = suppliers.set_index("supplier_id")[["supplier_name"]]
sheet = names.join(sheet, validate="one_to_one")
sheet.to_csv("output/supplier_sheet.csv", float_format="%.2f")
print("Rows with a name and figures:", len(sheet.dropna()), "of", len(sheet))
