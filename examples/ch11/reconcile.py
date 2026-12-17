"""A join reconciliation record: rows, distinct keys, and money before and after."""

import pandas as pd

from join_checks import snapshot

lines = pd.read_csv("data/synthetic/sales.csv")
products = pd.read_csv("data/clean/products_clean.csv")
shipments = pd.read_csv("data/clean/shipments_clean.csv")
suppliers = pd.read_csv("data/synthetic/suppliers.csv")
after_discount = lines["quantity"] * lines["unit_price"] - lines["discount_amount"]
lines["net_sales"] = after_discount.where(~lines["returned"], 0.0)
web = lines[lines["store_id"] == "WEB"]

steps = []


def check(step, before, after, key, money):
    """Record one join; the _merge column counts left rows that found no partner."""
    row = {"step": step}
    for when, table in [("before", before), ("after", after)]:
        for measure, value in snapshot(table, key, money).items():
            row[f"{measure}_{when}"] = value
    row["unmatched"] = int((after["_merge"] == "left_only").sum())
    steps.append(row)


a = web.merge(products[["product_id", "supplier_id"]], on="product_id", how="left",
              validate="many_to_one", indicator=True)  # fmt: skip
check("lines + products", web, a, "line_id", "net_sales")
b = a.drop(columns="_merge").merge(
    shipments, left_on=["transaction_id", "supplier_id"],
    right_on=["order_id", "supplier_id"], how="left", validate="many_to_one",
    indicator=True,
)  # fmt: skip
check("+ shipments", a, b, "line_id", "net_sales")
c = shipments.merge(suppliers, on="supplier_id", how="left",
                    validate="many_to_one", indicator=True)  # fmt: skip
check("shipments + suppliers", shipments, c, "shipment_id", "shipping_cost")

record = pd.DataFrame(steps, dtype=object).set_index("step")
print(record.T.to_string())
