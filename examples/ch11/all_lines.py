"""Stack the store lines and the online lines (now with their shipment) again."""

import pandas as pd

lines = pd.read_csv("data/synthetic/sales.csv")
products = pd.read_csv("data/clean/products_clean.csv")
shipments = pd.read_csv("data/clean/shipments_clean.csv")
after_discount = lines["quantity"] * lines["unit_price"] - lines["discount_amount"]
lines["net_sales"] = after_discount.where(~lines["returned"], 0.0)

store = lines[lines["store_id"] != "WEB"]
web = lines[lines["store_id"] == "WEB"].merge(
    products[["product_id", "supplier_id"]], on="product_id", validate="many_to_one"
)
web = web.merge(shipments, left_on=["transaction_id", "supplier_id"],
                right_on=["order_id", "supplier_id"], how="left",
                validate="many_to_one")  # fmt: skip

combined = pd.concat([store, web], ignore_index=True)
print(f"Store lines {len(store):,} + online lines {len(web):,} = "
      f"{len(combined):,} rows")  # fmt: skip
extra = [column for column in web.columns if column not in store.columns]
print("Columns only the online piece had:")
print("  " + ", ".join(extra[:4]))
print("  " + ", ".join(extra[4:]))
print("Rows with no shipment_id:", int(combined["shipment_id"].isna().sum()))
print(f"Net sales: ${lines['net_sales'].sum():,.2f} before, "
      f"${combined['net_sales'].sum():,.2f} after")  # fmt: skip
