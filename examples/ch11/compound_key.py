"""Match each online line to the one shipment that carried it: order and supplier."""

import pandas as pd

lines = pd.read_csv("data/synthetic/sales.csv")
products = pd.read_csv("data/raw/products_raw.csv")
shipments = pd.read_csv("data/raw/shipments_raw.csv")

stale = (products["product_id"] == "P017") & (products["supplier_id"] == "SUP02")
products = products.loc[~stale, ["product_id", "supplier_id"]]
web = lines[lines["store_id"] == "WEB"].merge(products, on="product_id",
                                              validate="many_to_one")  # fmt: skip
web = web.rename(columns={"transaction_id": "order_id"})
print("Shipment key (order_id, supplier_id) unique:",
      not shipments.duplicated(subset=["order_id", "supplier_id"]).any())  # fmt: skip

matched = web.merge(shipments, on=["order_id", "supplier_id"], how="outer",
                    validate="many_to_one", indicator=True)  # fmt: skip
print("Online lines:", len(web), "| rows after the join:", len(matched))
print(matched["_merge"].value_counts().to_string())

no_line = matched[matched["_merge"] == "right_only"]
print("Shipments with no line, by supplier_id:",
      no_line["supplier_id"].value_counts().to_dict())  # fmt: skip
print("Their ship dates:", no_line["ship_date"].min(), "to", no_line["ship_date"].max())
