"""Apply the three key repairs once and save the tables, leaving the raw files alone."""

import os

import pandas as pd

from join_checks import key_report

products = pd.read_csv("data/raw/products_raw.csv")
customers = pd.read_csv("data/raw/customers_raw.csv")
shipments = pd.read_csv("data/raw/shipments_raw.csv")

# 1. Wen Zhao: SUP06 replaced SUP02 for P017; retire the old product row.
stale = (products["product_id"] == "P017") & (products["supplier_id"] == "SUP02")
products = products[~stale]

# 2. The web platform's placeholder record has no customer ID; it is not a member.
customers = customers.dropna(subset=["customer_id"])

# 3. Wen Zhao: one supplier portal wrote SUP06 as "SUP-6" from October 1 to 20.
wrong_code = shipments["supplier_id"] == "SUP-6"
shipments["supplier_id_corrected"] = wrong_code
shipments.loc[wrong_code, "supplier_id"] = "SUP06"

os.makedirs("output", exist_ok=True)
for name, table, key in [("products", products, "product_id"),
                         ("customers", customers, "customer_id"),
                         ("shipments", shipments, "shipment_id")]:  # fmt: skip
    table.to_csv(f"output/{name}_clean.csv", index=False, float_format="%.2f")
    print(name, key_report(table, key))
print("Shipments relabeled:", int(shipments["supplier_id_corrected"].sum()))
