"""Which orders choose Priority, and which supplier ships them?"""

import pandas as pd

orders = pd.read_csv("data/synthetic/orders.csv")
sales = pd.read_csv("data/synthetic/sales.csv")
products = pd.read_csv("data/clean/products_clean.csv")

# Which orders contain at least one small appliance?
web = sales[sales["store_id"] == "WEB"].merge(
    products[["product_id", "category", "supplier_id"]], on="product_id",
    how="left", validate="many_to_one")  # fmt: skip
has_appliance = web.groupby("transaction_id")["category"].apply(
    lambda c: (c == "Small Appliances").any()).rename("has_appliance")  # fmt: skip
shipped = orders.merge(has_appliance, left_on="order_id", right_index=True,
                       how="inner", validate="one_to_one")  # fmt: skip
share = pd.crosstab(shipped["has_appliance"], shipped["service_level"],
                    normalize="index", margins=True)  # fmt: skip
print(share.round(3).to_string())
print("Orders:", shipped["has_appliance"].value_counts().to_dict())

# And who supplies the small appliances?
print(products.groupby("supplier_id")["category"].unique().to_string())
